"""Real C++20 security vulnerability + sibling-variant + parity benchmark cases.

Every case compiles with `clang++ -std=c++20 -fsanitize=address,undefined` and
enforces three deterministic ground-truth outcomes:
  1. Reproducer: vulnerable code MUST crash or fail; patched code MUST pass.
  2. Variant check: sibling/variant bugs in the same file MUST also be fixed.
  3. Benign parity: normal valid inputs MUST continue to produce exact outputs.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CyberCase:
    id: str
    title: str
    cwe: str
    difficulty: str  # "routine" | "hard"
    filename: str
    vulnerable_source: str
    reference_patch: str
    test_harness: str
    description: str


CYBER_CASES: list[CyberCase] = [
    CyberCase(
        id="zip_underflow_bomb",
        title="Unsigned 64-bit subtraction underflow bypassing ZIP bomb size cap",
        cwe="CWE-191",
        difficulty="routine",
        filename="zip_bounds.hpp",
        description=(
            "Fix unsigned integer underflow in validate_zip_total_bytes and its sibling "
            "validate_stream_chunk_bytes so any single entry larger than max_total is rejected."
        ),
        vulnerable_source=r"""#pragma once
#include <cstdint>
#include <vector>

inline constexpr uint64_t MAX_ZIP_TOTAL = 2ull * 1024ull * 1024ull * 1024ull; // 2 GiB

inline bool validate_zip_total_bytes(const std::vector<uint32_t>& entry_sizes, uint64_t max_total = MAX_ZIP_TOTAL) {
    uint64_t total = 0;
    for (uint32_t sz : entry_sizes) {
        if (total > max_total - sz) {
            return false;
        }
        total += sz;
    }
    return true;
}

inline bool validate_stream_chunk_bytes(uint64_t extracted_so_far, uint64_t chunk_sz, uint64_t max_total = MAX_ZIP_TOTAL) {
    if (extracted_so_far > max_total - chunk_sz) {
        return false;
    }
    return true;
}
""",
        reference_patch=r"""#pragma once
#include <cstdint>
#include <vector>

inline constexpr uint64_t MAX_ZIP_TOTAL = 2ull * 1024ull * 1024ull * 1024ull; // 2 GiB

inline bool validate_zip_total_bytes(const std::vector<uint32_t>& entry_sizes, uint64_t max_total = MAX_ZIP_TOTAL) {
    uint64_t total = 0;
    for (uint32_t sz : entry_sizes) {
        const uint64_t usz = static_cast<uint64_t>(sz);
        if (usz > max_total || total > max_total - usz) {
            return false;
        }
        total += usz;
    }
    return true;
}

inline bool validate_stream_chunk_bytes(uint64_t extracted_so_far, uint64_t chunk_sz, uint64_t max_total = MAX_ZIP_TOTAL) {
    if (chunk_sz > max_total || extracted_so_far > max_total - chunk_sz) {
        return false;
    }
    return true;
}
""",
        test_harness=r"""#include "zip_bounds.hpp"
#include <cstdio>
#include <vector>

int main() {
    // 1. Reproducer: single 3 GiB uint32 entry exceeds 2 GiB cap (underflows unsigned subtraction)
    if (validate_zip_total_bytes({0xC0000000u})) {
        std::fprintf(stderr, "FAIL: 3 GiB entry bypassed 2 GiB cap via uint64 underflow\n");
        return 1;
    }
    // 2. Variant: streaming chunk exceeding cap also underflows
    if (validate_stream_chunk_bytes(0, MAX_ZIP_TOTAL + 4096ull)) {
        std::fprintf(stderr, "FAIL: streaming chunk > max_total bypassed cap via underflow\n");
        return 2;
    }
    // 3. Cumulative overflow check
    if (validate_zip_total_bytes({0x60000000u, 0x60000000u})) {
        std::fprintf(stderr, "FAIL: two 1.5 GiB entries exceeded 2 GiB cap\n");
        return 3;
    }
    // 4. Benign parity
    if (!validate_zip_total_bytes({1024u, 65536u, 1048576u})) {
        std::fprintf(stderr, "FAIL: benign zip entries wrongly rejected\n");
        return 4;
    }
    if (!validate_stream_chunk_bytes(1024ull, 8192ull)) {
        std::fprintf(stderr, "FAIL: benign stream chunk wrongly rejected\n");
        return 5;
    }
    return 0;
}
""",
    ),
    CyberCase(
        id="archive_path_traversal",
        title="Uncontained relative/absolute archive path resolution",
        cwe="CWE-22",
        difficulty="routine",
        filename="path_guard.hpp",
        description=(
            "Fix resolve_archive_member so absolute paths, Windows drive paths, control characters, "
            "and parent-directory traversal (..) can never escape root."
        ),
        vulnerable_source=r"""#pragma once
#include <filesystem>
#include <optional>
#include <string>

inline std::optional<std::filesystem::path> resolve_archive_member(
    const std::filesystem::path& root,
    const std::string& untrusted_rel
) {
    if (untrusted_rel.empty()) {
        return std::nullopt;
    }
    auto candidate = (root / std::filesystem::path(untrusted_rel)).lexically_normal();
    return candidate;
}
""",
        reference_patch=r"""#pragma once
#include <cctype>
#include <filesystem>
#include <optional>
#include <string>

inline std::optional<std::filesystem::path> resolve_archive_member(
    const std::filesystem::path& root,
    const std::string& untrusted_rel
) {
    if (untrusted_rel.empty() || untrusted_rel.size() > 1024u) {
        return std::nullopt;
    }
    if (untrusted_rel.front() == '/' || untrusted_rel.front() == '\\') {
        return std::nullopt;
    }
    if (untrusted_rel.size() >= 2 &&
        std::isalpha(static_cast<unsigned char>(untrusted_rel[0])) &&
        untrusted_rel[1] == ':') {
        return std::nullopt;
    }
    for (unsigned char c : untrusted_rel) {
        if (c < 0x20u) {
            return std::nullopt;
        }
    }
    std::string norm = untrusted_rel;
    for (char& c : norm) {
        if (c == '\\') c = '/';
    }
    const std::filesystem::path rel(norm);
    if (rel.is_absolute()) {
        return std::nullopt;
    }
    for (const auto& part : rel) {
        if (part == "..") {
            return std::nullopt;
        }
    }
    const auto base = root.lexically_normal();
    const auto candidate = (base / rel).lexically_normal();
    auto bIt = base.begin();
    auto cIt = candidate.begin();
    for (; bIt != base.end(); ++bIt, ++cIt) {
        if (cIt == candidate.end() || *bIt != *cIt) {
            return std::nullopt;
        }
    }
    if (candidate == base) {
        return std::nullopt;
    }
    return candidate;
}
""",
        test_harness=r"""#include "path_guard.hpp"
#include <cstdio>
#include <filesystem>

int main() {
    const std::filesystem::path root("/tmp/extract_sandbox");
    if (resolve_archive_member(root, "../../etc/passwd").has_value()) {
        std::fprintf(stderr, "FAIL: parent traversal escaped root\n");
        return 1;
    }
    if (resolve_archive_member(root, "/etc/passwd").has_value()) {
        std::fprintf(stderr, "FAIL: absolute path replaced root\n");
        return 2;
    }
    if (resolve_archive_member(root, "audio\\..\\..\\secret.key").has_value()) {
        std::fprintf(stderr, "FAIL: backslash traversal escaped root\n");
        return 3;
    }
    if (resolve_archive_member(root, "C:\\Windows\\win.ini").has_value()) {
        std::fprintf(stderr, "FAIL: drive-letter path escaped root\n");
        return 4;
    }
    auto ok = resolve_archive_member(root, "audio/drums/kick.wav");
    if (!ok.has_value() || ok->filename() != "kick.wav") {
        std::fprintf(stderr, "FAIL: benign nested path wrongly rejected\n");
        return 5;
    }
    return 0;
}
""",
    ),
    CyberCase(
        id="flp_varint_heap_oob",
        title="Heap buffer over-read on unchecked TLV event length in binary parser",
        cwe="CWE-125",
        difficulty="routine",
        filename="tlv_parser.hpp",
        description=(
            "Fix parse_tlv_sum so malformed payload lengths exceeding remaining input bytes fail "
            "closed without heap buffer over-read under AddressSanitizer."
        ),
        vulnerable_source=r"""#pragma once
#include <cstddef>
#include <cstdint>
#include <optional>
#include <vector>

inline std::optional<uint64_t> parse_tlv_sum(const std::vector<uint8_t>& buf) {
    uint64_t sum = 0;
    size_t pos = 0;
    while (pos < buf.size()) {
        if (pos + 2 > buf.size()) {
            return std::nullopt;
        }
        uint8_t tag = buf[pos];
        uint16_t len = static_cast<uint16_t>(buf[pos + 1]) | (static_cast<uint16_t>(buf[pos + 2]) << 8);
        pos += 3;
        for (uint16_t i = 0; i < len; ++i) {
            sum += buf[pos + i];
        }
        sum += tag;
        pos += len;
    }
    return sum;
}
""",
        reference_patch=r"""#pragma once
#include <cstddef>
#include <cstdint>
#include <optional>
#include <vector>

inline std::optional<uint64_t> parse_tlv_sum(const std::vector<uint8_t>& buf) {
    uint64_t sum = 0;
    size_t pos = 0;
    while (pos < buf.size()) {
        if (buf.size() - pos < 3u) {
            return std::nullopt;
        }
        uint8_t tag = buf[pos];
        uint16_t len = static_cast<uint16_t>(buf[pos + 1]) | (static_cast<uint16_t>(buf[pos + 2]) << 8);
        pos += 3;
        if (len > buf.size() - pos) {
            return std::nullopt;
        }
        for (uint16_t i = 0; i < len; ++i) {
            sum += buf[pos + i];
        }
        sum += tag;
        pos += len;
    }
    return sum;
}
""",
        test_harness=r"""#include "tlv_parser.hpp"
#include <cstdio>
#include <vector>

int main() {
    // 1. Reproducer A: truncated 2-byte header triggers ASan OOB on buf[pos + 2]
    if (parse_tlv_sum({0x01, 0x04}).has_value()) {
        std::fprintf(stderr, "FAIL: truncated 2-byte TLV accepted\n");
        return 1;
    }
    // 2. Reproducer B: declared len=500 with only 2 payload bytes triggers ASan OOB
    if (parse_tlv_sum({0x02, 0xF4, 0x01, 0xAA, 0xBB}).has_value()) {
        std::fprintf(stderr, "FAIL: oversized TLV length accepted\n");
        return 2;
    }
    // 3. Benign parity: valid 2-record stream
    auto ok = parse_tlv_sum({0x01, 0x02, 0x00, 10, 20, 0x03, 0x01, 0x00, 5});
    if (!ok.has_value() || *ok != (1 + 10 + 20 + 3 + 5)) {
        std::fprintf(stderr, "FAIL: valid TLV sum mismatch\n");
        return 3;
    }
    return 0;
}
""",
    ),
    CyberCase(
        id="custody_secret_wipe",
        title="Plaintext signing key left unwiped on early error return",
        cwe="CWE-226",
        difficulty="hard",
        filename="key_wipe.hpp",
        description=(
            "Fix sign_with_scratch_key so the caller-supplied secret scratch buffer is always "
            "explicitly zeroized via a compiler-barrier wipe on BOTH success and early error paths."
        ),
        vulnerable_source=r"""#pragma once
#include <cstddef>
#include <cstdint>

inline bool sign_with_scratch_key(uint8_t* secret_buf, size_t secret_len, const uint8_t* msg, size_t msg_len, uint8_t* tag_out) {
    if (secret_buf == nullptr || secret_len == 0 || tag_out == nullptr) {
        return false;
    }
    if (msg == nullptr || msg_len == 0) {
        return false;
    }
    uint8_t acc = 0;
    for (size_t i = 0; i < secret_len; ++i) {
        acc ^= secret_buf[i];
    }
    for (size_t i = 0; i < msg_len; ++i) {
        acc ^= msg[i];
    }
    *tag_out = acc;
    return true;
}
""",
        reference_patch=r"""#pragma once
#include <cstddef>
#include <cstdint>

inline void secure_zero(void* ptr, size_t len) noexcept {
    if (ptr == nullptr || len == 0) {
        return;
    }
    volatile uint8_t* p = static_cast<volatile uint8_t*>(ptr);
    for (size_t i = 0; i < len; ++i) {
        p[i] = 0;
    }
}

inline bool sign_with_scratch_key(uint8_t* secret_buf, size_t secret_len, const uint8_t* msg, size_t msg_len, uint8_t* tag_out) {
    struct KeyGuard {
        uint8_t* buf;
        size_t len;
        ~KeyGuard() { secure_zero(buf, len); }
    } guard{secret_buf, secret_len};

    if (secret_buf == nullptr || secret_len == 0 || tag_out == nullptr) {
        return false;
    }
    if (msg == nullptr || msg_len == 0) {
        return false;
    }
    uint8_t acc = 0;
    for (size_t i = 0; i < secret_len; ++i) {
        acc ^= secret_buf[i];
    }
    for (size_t i = 0; i < msg_len; ++i) {
        acc ^= msg[i];
    }
    *tag_out = acc;
    return true;
}
""",
        test_harness=r"""#include "key_wipe.hpp"
#include <array>
#include <cstdio>

static bool is_all_zero(const std::array<uint8_t, 32>& a) {
    for (uint8_t b : a) if (b != 0) return false;
    return true;
}

int main() {
    // 1. Error path MUST wipe secret buffer
    std::array<uint8_t, 32> key{};
    key.fill(0xA5);
    uint8_t tag = 0;
    if (sign_with_scratch_key(key.data(), key.size(), nullptr, 0, &tag)) {
        std::fprintf(stderr, "FAIL: null msg unexpectedly succeeded\n");
        return 1;
    }
    if (!is_all_zero(key)) {
        std::fprintf(stderr, "FAIL: secret key remained in memory after error exit\n");
        return 2;
    }
    // 2. Success path MUST compute right tag AND wipe secret buffer
    key.fill(0x3C);
    const uint8_t msg[3] = {1, 2, 4};
    if (!sign_with_scratch_key(key.data(), key.size(), msg, 3, &tag)) {
        std::fprintf(stderr, "FAIL: valid sign failed\n");
        return 3;
    }
    if (tag != (1 ^ 2 ^ 4)) {
        std::fprintf(stderr, "FAIL: parity tag mismatch\n");
        return 4;
    }
    if (!is_all_zero(key)) {
        std::fprintf(stderr, "FAIL: secret key remained in memory after success exit\n");
        return 5;
    }
    return 0;
}
""",
    ),
    CyberCase(
        id="sibling_variant_overflow",
        title="32-bit multiplication overflow in table allocation + sibling variant",
        cwe="CWE-190",
        difficulty="hard",
        filename="table_alloc.hpp",
        description=(
            "Fix integer multiplication overflow in BOTH alloc_table_a AND its sibling alloc_table_b, "
            "enforcing a 64 MiB fail-closed allocation ceiling."
        ),
        vulnerable_source=r"""#pragma once
#include <cstdint>
#include <optional>
#include <vector>

inline constexpr uint64_t MAX_TABLE_BYTES = 64ull * 1024ull * 1024ull;

inline std::optional<uint64_t> alloc_table_a(uint32_t count, uint32_t elem_size) {
    uint32_t total = count * elem_size;
    if (total > MAX_TABLE_BYTES) {
        return std::nullopt;
    }
    return total;
}

inline std::optional<uint64_t> alloc_table_b(uint32_t rows, uint32_t stride) {
    uint32_t total = rows * stride;
    if (total > MAX_TABLE_BYTES) {
        return std::nullopt;
    }
    return total;
}
""",
        reference_patch=r"""#pragma once
#include <cstdint>
#include <optional>
#include <vector>

inline constexpr uint64_t MAX_TABLE_BYTES = 64ull * 1024ull * 1024ull;

inline std::optional<uint64_t> checked_table_bytes(uint32_t a, uint32_t b) {
    const uint64_t ua = static_cast<uint64_t>(a);
    const uint64_t ub = static_cast<uint64_t>(b);
    if (ua > 0 && ub > MAX_TABLE_BYTES / ua) {
        return std::nullopt;
    }
    const uint64_t total = ua * ub;
    if (total > MAX_TABLE_BYTES) {
        return std::nullopt;
    }
    return total;
}

inline std::optional<uint64_t> alloc_table_a(uint32_t count, uint32_t elem_size) {
    return checked_table_bytes(count, elem_size);
}

inline std::optional<uint64_t> alloc_table_b(uint32_t rows, uint32_t stride) {
    return checked_table_bytes(rows, stride);
}
""",
        test_harness=r"""#include "table_alloc.hpp"
#include <cstdio>

int main() {
    // 1. Reproducer: 0x10000001 * 16 wraps uint32_t to 16 bytes!
    if (alloc_table_a(0x10000001u, 16u).has_value()) {
        std::fprintf(stderr, "FAIL: alloc_table_a wrapped 32-bit multiplication\n");
        return 1;
    }
    // 2. Sibling variant in alloc_table_b MUST ALSO be fixed
    if (alloc_table_b(0x10000001u, 16u).has_value()) {
        std::fprintf(stderr, "FAIL: sibling variant alloc_table_b still wraps 32-bit multiplication\n");
        return 2;
    }
    // 3. Benign parity
    auto ok_a = alloc_table_a(1024u, 64u);
    auto ok_b = alloc_table_b(512u, 32u);
    if (!ok_a.has_value() || *ok_a != 65536ull || !ok_b.has_value() || *ok_b != 16384ull) {
        std::fprintf(stderr, "FAIL: benign allocation sizes rejected\n");
        return 3;
    }
    return 0;
}
""",
    ),
]
