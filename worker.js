/**
 * Git Smart HTTP & GitHub-mirror router for recipes.c21r.com (Cloudflare Workers Static Assets).
 *
 * Normal static assets (/index.html, /app.js, /raw/*, /archives/*, /recipe/<slug>/,
 * /BobClawblaw/<slug>/, /<slug>/) are served directly from edge storage without invoking
 * this Worker. Unmatched paths reach fetch():
 *
 *   1. Git Smart HTTP v1 for every mirrored repo (all 51 recipes + TensorFold + recipe-harness),
 *      accessible via /git/<repo>[.git], /BobClawblaw/<repo>[.git], or /<repo>.git:
 *        - GET  .../info/refs?service=git-upload-pack -> streams prebuilt smart-refs.bin
 *        - POST .../git-upload-pack                   -> streams "0008NAK\n" + pack-XX.bin chunks
 *   2. /BobClawblaw/<repo>/raw/<branch>/<path> -> serves /raw/<canonical>/<path>
 *   3. /BobClawblaw/<repo>/(blob|tree)/<branch>/<path> -> redirects into SPA file browser
 *   4. /bobclawblaw/<repo> (case-insensitive) -> redirects to /recipe/<canonical>/
 *   5. /recipe-harness/<rest> -> redirects to /<rest>
 *   6. Everything else -> returns /404.html with HTTP 404 and clean headers.
 */

let cachedRoutes = null;
const NAK_BYTES = new TextEncoder().encode("0008NAK\n");

async function loadRoutes(env, origin) {
  if (cachedRoutes) return cachedRoutes;
  try {
    const resp = await env.ASSETS.fetch(new Request(`${origin}/data/mirror-routes.json`));
    if (resp.ok) {
      cachedRoutes = await resp.json();
      return cachedRoutes;
    }
  } catch (_) {
    // Fall back to empty map if mirror-routes.json is absent
  }
  return { owner: "cantkow", recipes: {}, git: {} };
}

async function fetchAsset(env, origin, assetPath, method = "GET") {
  return env.ASSETS.fetch(new Request(`${origin}${assetPath}`, { method }));
}

async function handleGitInfoRefs(env, origin, canon) {
  const resp = await fetchAsset(env, origin, `/git/${canon}.git/smart-refs.bin`);
  if (!resp.ok) {
    return new Response("Repository not found\n", {
      status: 404,
      headers: { "content-type": "text/plain; charset=utf-8" },
    });
  }
  const buf = await resp.arrayBuffer();
  return new Response(buf, {
    status: 200,
    headers: {
      "content-type": "application/x-git-upload-pack-advertisement",
      "content-length": String(buf.byteLength),
      "cache-control": "no-cache",
    },
  });
}

async function handleGitUploadPack(request, env, ctx, origin, canon) {
  // Drain request body cleanly so HTTP/2 POST streams close without RST_STREAM
  try {
    if (request.body) {
      await request.arrayBuffer();
    }
  } catch (_) {}

  const mResp = await fetchAsset(env, origin, `/git/${canon}.git/pack-manifest.json`);
  if (!mResp.ok) {
    return new Response("Repository pack not found\n", {
      status: 404,
      headers: { "content-type": "text/plain; charset=utf-8" },
    });
  }
  const manifest = await mResp.json();
  const chunks = Array.isArray(manifest.chunks) ? manifest.chunks : [];
  const totalBytes = Number(manifest.total_bytes || 0);

  const { readable, writable } = new TransformStream();
  const pump = (async () => {
    const writer = writable.getWriter();
    try {
      await writer.write(NAK_BYTES);
      for (const cname of chunks) {
        const cResp = await fetchAsset(env, origin, `/git/${canon}.git/${cname}`);
        if (!cResp.ok || !cResp.body) {
          throw new Error(`Missing pack chunk ${canon}/${cname}: HTTP ${cResp.status}`);
        }
        const reader = cResp.body.getReader();
        while (true) {
          const { done, value } = await reader.read();
          if (done) break;
          if (value && value.byteLength) {
            await writer.write(value);
          }
        }
      }
      await writer.close();
    } catch (err) {
      await writer.abort(err);
    }
  })();
  ctx.waitUntil(pump);

  return new Response(readable, {
    status: 200,
    headers: {
      "content-type": "application/x-git-upload-pack-result",
      "content-length": String(NAK_BYTES.byteLength + totalBytes),
      "cache-control": "no-cache",
    },
  });
}

function parseGitEndpoint(pathname) {
  // Matches:
  //   /git/<repo>[.git]/(info/refs|git-upload-pack)
  //   /BobClawblaw/<repo>[.git]/(info/refs|git-upload-pack)
  //   /<repo>[.git]/(info/refs|git-upload-pack)
  let m = pathname.match(/^\/git\/([^/]+?)(?:\.git)?\/(info\/refs|git-upload-pack)$/i);
  if (m) return { rawName: decodeURIComponent(m[1]), action: m[2].toLowerCase() };
  m = pathname.match(/^\/(?:(?:cantkow|bobclawblaw)\/)?([^/]+?)(?:\.git)?\/(info\/refs|git-upload-pack)$/i);
  if (m) return { rawName: decodeURIComponent(m[1]), action: m[2].toLowerCase() };
  return null;
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    const pathname = url.pathname;
    const routes = await loadRoutes(env, url.origin);
    const gitMap = routes.git || {};
    const recipeMap = routes.recipes || {};

    // 1. Git Smart HTTP endpoints (info/refs and git-upload-pack)
    const gitEp = parseGitEndpoint(pathname);
    if (gitEp) {
      const canon = gitMap[gitEp.rawName.toLowerCase()];
      if (!canon) {
        return new Response("Repository not found\n", {
          status: 404,
          headers: { "content-type": "text/plain; charset=utf-8" },
        });
      }
      if (gitEp.action === "info/refs") {
        return handleGitInfoRefs(env, url.origin, canon);
      }
      if (gitEp.action === "git-upload-pack" && request.method === "POST") {
        return handleGitUploadPack(request, env, ctx, url.origin, canon);
      }
      return new Response("Method not allowed\n", {
        status: 405,
        headers: { "content-type": "text/plain; charset=utf-8" },
      });
    }

    // 2. /recipe-harness/<rest> (direct swap from bobclawblaw.github.io/recipe-harness/...)
    if (pathname === "/recipe-harness" || pathname.startsWith("/recipe-harness/")) {
      const rest = pathname.slice("/recipe-harness".length) || "/";
      return Response.redirect(`${url.origin}${rest}${url.search}`, 302);
    }

    // 3. GitHub-style browse/raw shortcuts: /BobClawblaw/<repo>[/<subpath>] or /<repo>
    const ownerMatch = pathname.match(/^\/(?:(?:cantkow|bobclawblaw)\/)?([^/]+?)(?:\.git)?(?:\/(.*))?$/i);
    const isOwnerPrefixed = /^\/(?:cantkow|bobclawblaw)(\/|$)/i.test(pathname);
    if (ownerMatch && ownerMatch[1]) {
      const rawSlug = decodeURIComponent(ownerMatch[1]);
      const slugLower = rawSlug.toLowerCase();
      const rest = (ownerMatch[2] || "").replace(/^\/+/, "");

      // 3a. Raw file URL: /BobClawblaw/<repo>/raw/<branch>/<path>
      const rawMatch = rest.match(/^raw\/[^/]+\/(.+)$/);
      if (rawMatch && recipeMap[slugLower]) {
        const resp = await fetchAsset(
          env,
          url.origin,
          `/raw/${recipeMap[slugLower]}/${rawMatch[1]}`,
          request.method === "HEAD" ? "HEAD" : "GET"
        );
        if (resp.status !== 404) return resp;
      }

      // 3b. Blob or tree URL: /BobClawblaw/<repo>/(blob|tree)/<branch>/<path>
      const browseMatch = rest.match(/^(blob|tree)\/[^/]+(?:\/(.*))?$/);
      if (browseMatch && recipeMap[slugLower]) {
        const canon = recipeMap[slugLower];
        const sub = (browseMatch[2] || "").replace(/^\/+|\/+$/g, "");
        const param = browseMatch[1] === "blob" && sub
          ? `?tab=files&file=${encodeURIComponent(sub)}`
          : (sub ? `?tab=files&dir=${encodeURIComponent(sub)}` : "?tab=files");
        return Response.redirect(`${url.origin}/recipe/${encodeURIComponent(canon)}/${param}`, 302);
      }

      // 3c. Case-insensitive repo landing redirects (/bobclawblaw/<repo> or /<repo>)
      if (!rest) {
        if (slugLower === "tensorfold") {
          return Response.redirect(`${url.origin}/recipes/?mirror=tensorfold`, 302);
        }
        if (slugLower === "recipe-harness") {
          return Response.redirect(`${url.origin}/`, 302);
        }
        if (recipeMap[slugLower]) {
          return Response.redirect(`${url.origin}/recipe/${encodeURIComponent(recipeMap[slugLower])}/`, 302);
        }
        if (isOwnerPrefixed) {
          return Response.redirect(`${url.origin}/recipes/`, 302);
        }
      }
    }

    // 4. Plain-text 404 for unknown git paths
    if (pathname.startsWith("/git/") || /\.git(\/|$)/i.test(pathname)) {
      return new Response("Not found\n", {
        status: 404,
        headers: { "content-type": "text/plain; charset=utf-8" },
      });
    }

    // 5. Custom HTML 404 page (clean headers only)
    const notFound = await fetchAsset(env, url.origin, "/404.html");
    const html = await notFound.text();
    return new Response(html, {
      status: 404,
      headers: {
        "content-type": "text/html; charset=utf-8",
        "cache-control": "no-store",
      },
    });
  },
};
