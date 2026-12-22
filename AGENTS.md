# Working in recipe-harness (any machine, any session)

## The served-stats document: always current

`STATS.md`, `STATS.txt` and `STATS.pdf` are one document in three formats: every model we have served, on every
machine, with its measured performance and quality. They are rendered from the ledger, `stats/<target>.json` (and
`stats/logic/<target>.json` for full Before/After logic transcripts). Every push to `main` also builds and deploys the
interactive GitHub Pages dashboard (including clean per-test permalinks under `/logic/` and `/target/`) automatically.

**Every time stats change, update the document in all three formats and push it.** That means after:
- a kept `python3 -m harness run` or `python3 -m harness logic` (both record themselves and render all three);
- a `python3 -m harness export` (records and renders too);
- a recipe republish, a new evidence folder, or numbers measured any other way. Bring them in, then render:
  - a harness run: `python3 -m harness stats [runs/<target>/<run>]`;
  - a recipe's published evidence: `python3 -m harness stats --import-evidence <recipe checkout> --target <name>
    --model-name "<model>" --hardware "<hardware>" --engine "<engine>" --source github.com/<owner>/<recipe>`;
  - numbers that fit neither (README-only): a row in `stats/notes.md`, then `python3 -m harness stats`.

Then, every time:
1. `python3 -m harness scrub . --diff` (nothing personal or machine-specific may be committed);
2. `git pull --rebase` (other machines add their own targets' runs);
3. commit `stats/` and `STATS.md`, `STATS.txt`, `STATS.pdf` together, and push.

Never edit the three STATS files by hand: change the ledger or `stats/notes.md` and render.

## Targets

Every model and machine is its own target (`targets/<name>.toml`) with `model_name`, `hardware` and `engine` set, so
it gets its own row in the overview. Machine-specific values go in `targets/<name>.local.toml` (git-ignored).

## Measuring

By default, `python3 -m harness run <target>` (and `python3 -m harness logic <target-or-url>`) runs the
fast initial quality gate (`plans/logic.toml`, ~2-3 minutes): the 10-question logic battery (thinking off at 16,384 tokens
+ thinking on up to 50,176 tokens, auto-capped to the server window), `structured` output, `tools` calling, the
built-in offline `vision` check (auto-skipped on text-only models), and `speculative` decoding (drafted vs undrafted
tok/s, speedup, and bit-for-bit greedy parity). Use `--plan logic-only` (or `--logic-only`) to run strictly the 10 logic
questions. Longer throughput, serving, soak, and full quality suites (`--plan quick`, `quick-soak`, `quality-off`,
`thinking`, `full`) are optional opt-in plans.

Kept or quoted numbers for a TensorFold recipe come from `python3 -m harness run <target> [--plan <plan>]` or
`python3 -m harness logic <target>`, not ad-hoc scripts. Targets on TensorFold's native server set
`commands.server_log` so the ruler records the engine's rounds.

## Publishing

`runs/` and `*.local.toml` never leave the machine. Scrub before every commit.

Every push to `main` (and any local `python3 -m harness site --require-og` or `--deploy` build) automatically generates dedicated 1200x630 Open Graph / Twitter Card PNG social media graphics under `_site/og/` for **every page** on `recipes.c21r.com` (overview, recipes, recipe docs, model families, targets, individual runs, 10-question logic hubs and per-question traces, quantization showdowns, modality sub-hubs including `/modalities/games/`, TensorFold mirror, and standalone WebGL2 demo / 3D game / 3D voxel `.scene.html` pages) and enforces 100% HTML OG coverage verification before deployment.

**Optional Torchlight Depths 3D game suite:** Whenever you optionally run Torchlight Depths (`python3 -m harness run <target> --plan torchlight-depths --no-restart` or `python3 -m harness demo <target> --scene torchlight-depths`), it records into `stats/<target>.json` and copies badge-stamped HTML + hero PNG + 8-frame gameplay storyboard artifacts under `stats/demos/<target>/` automatically. Commit `stats/` (including `stats/demos/<target>/`) and `STATS.*`, scrub (`python3 -m harness scrub . --diff`), and push `main` so the playable Torchlight Depths demo publishes automatically to the model family page (`https://recipes.c21r.com/models/<family>/`), the target dossier (`https://recipes.c21r.com/target/<target>/`), any linked recipe page, and the 3D Games hub (`https://recipes.c21r.com/modalities/games/`).

**Every recipe README must include its 10-question logic harness results** (Thinking Off vs Thinking On, with per-question
links to the live Before/After + Chain-of-Thought diffs), generated via `python3 -m harness tables runs/<target>/<run>`,
and every recipe repository's GitHub **About** homepage URL should link to its `recipes.c21r.com` test run permalink:
`gh repo edit cantkow/<recipe> --homepage "https://recipes.c21r.com/target/<target>/<run>/"`.
