"""Authoritative weight type, active weight size, and disk storage metadata for recipe-harness.

Resolution priority for any target:
1. Explicit fields in ``targets/<target>.toml`` (or recorded ledger runs):
   ``weight_type``, ``weight_size_gib``, ``disk_storage_gib``, ``params``, ``storage_note``.
2. Verified catalog entries measured from pinned Hugging Face Hub blobs, local checkpoint byte
   counts, and committed target/recipe specifications (never guessed or fabricated).
3. Deterministic extraction of precision/quantization type and explicit GiB sizes stated in
   the target's ``model_name`` / ``description`` / ``engine`` strings so new future targets
   automatically display weight metadata even before explicit fields are added.
"""

from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Any

# Weight/quantization format categories for consistent UI badges and filtering.
KIND_LABELS: dict[str, str] = {
    "official": "Official",
    "exl3": "EXL3",
    "fitq2": "FITQ 2.0",
    "mlx": "MLX / Affine",
    "nvfp4": "NVFP4 / MXFP4",
    "int4": "INT4 / Mixed",
    "cloud": "Cloud API",
    "other": "Other",
}

# Verified catalog of primary measurements (Hugging Face blobs API, local safetensors/dir byte
# counts, and committed target/recipe specs).
# Tuple fields:
#   weight_type (str | None): human-readable precision / quantization format
#   weight_gib  (float | None): loaded/resident model weight size in GiB (excluding NVMe-only tables)
#   disk_gib    (float | None): total on-disk storage space in GiB (checkpoint + offloaded tables + drafter)
#   params      (str | None): parameter count (e.g. "220.3B", "35B-A3B", "1.1T / 55B")
#   note        (str | None): concise breakdown when disk storage differs from loaded weights
VERIFIED_TARGETS: dict[str, dict[str, Any]] = {
    # --- Ajax-9B (Official BF16 + PEFT LoRA + MTP + Vision) ---
    "ajax-9b-bf16-m5-ultra": {
        "type": "BF16 + PEFT LoRA (Official)",
        "weight_gib": 18.22,
        "disk_gib": 18.40,
        "params": "9B",
        "note": "18.06 GiB BF16 base+vision+MTP + 0.16 GiB packed BF16 ajax-adapter (0.32 GiB F32 on disk)",
    },
    "ajax-9b-bf16-rtx5090": {
        "type": "BF16 + PEFT LoRA (Official)",
        "weight_gib": 18.22,
        "disk_gib": 18.40,
        "params": "9B",
        "note": "18.06 GiB BF16 base+vision+MTP + 0.16 GiB packed BF16 ajax-adapter (0.32 GiB F32 on disk)",
    },
    # --- ACE-Music-V1-Flash ---
    "ace-music-v1-flash-m5": {
        "type": "BF16 + FP32 VAE (Official)",
        "weight_gib": 12.68,
        "disk_gib": 12.73,
        "params": None,
        "note": "BF16 LM + DSpark + 24L DiT + FP32 EAR-VAE2",
    },
    # --- Amazon Ergo 1.1T ---
    "ergo-exl3-2x-m5-ultra": {
        "type": "EXL3 4.0bpw mcg + Q4 dense",
        "weight_gib": 552.26,
        "disk_gib": 558.33,
        "params": "1.1T / 55B",
        "note": "552.30 GiB EXL3 4.0bpw checkpoint + 6.03 GiB Ergo-dspark",
    },
    # --- Bimo-7B ---
    "bimo-7b-m5": {
        "type": "BF16 (Official)",
        "weight_gib": 14.19,
        "disk_gib": 14.20,
        "params": "7.6B",
    },
    "bimo-7b-tools-m5": {
        "type": "BF16 (Official)",
        "weight_gib": 14.19,
        "disk_gib": 14.20,
        "params": "7.6B",
    },
    # --- DeepSeek-V4.1-Flash ---
    "deepseek-v41-m5": {
        "type": "MLX 2/3-bit experts + 8-bit dense",
        "weight_gib": 200.52,
        "disk_gib": 389.35,
        "params": "763B",
        "note": "200.52 GiB resident weights + 188.83 GiB mmap'd Engram on SSD",
    },
    "dsv41-1017-ablit": {
        "type": "EXL3 2.9bpw",
        "weight_gib": 196.27,
        "disk_gib": 385.17,
        "params": "763B",
        "note": "196.34 GiB EXL3 2.9bpw + 188.83 GiB Engram",
    },
    "dsv41-1017-gb10": {
        "type": "EXL3 2.9bpw",
        "weight_gib": 196.27,
        "disk_gib": 385.17,
        "params": "763B",
        "note": "196.34 GiB EXL3 2.9bpw + 188.83 GiB Engram",
    },
    "dsv41-1017-gb10-native": {
        "type": "EXL3 2.9bpw",
        "weight_gib": 196.27,
        "disk_gib": 385.17,
        "params": "763B",
        "note": "196.34 GiB EXL3 2.9bpw + 188.83 GiB Engram",
    },
    "dsv41-1017-gb10-native-vision": {
        "type": "EXL3 2.9bpw",
        "weight_gib": 196.27,
        "disk_gib": 385.17,
        "params": "763B",
        "note": "196.34 GiB EXL3 2.9bpw + 188.83 GiB Engram",
    },
    "dsv41-1017-gb10-native-vision8": {
        "type": "EXL3 2.9bpw",
        "weight_gib": 196.27,
        "disk_gib": 385.17,
        "params": "763B",
        "note": "196.34 GiB EXL3 2.9bpw + 188.83 GiB Engram",
    },
    "dsv41-1017-gb10-sparks": {
        "type": "EXL3 2.9bpw",
        "weight_gib": 196.27,
        "disk_gib": 385.17,
        "params": "763B",
        "note": "196.34 GiB EXL3 2.9bpw + 188.83 GiB Engram",
    },
    "dsv41-1017-keys-gb10": {
        "type": "EXL3 2.9bpw + Keys overlay",
        "weight_gib": 199.32,
        "disk_gib": 388.22,
        "params": "763B",
        "note": "196.34 GiB EXL3 2.9bpw + 3.05 GiB Keys overlay + 188.83 GiB Engram",
    },
    "dsv41-1214-derisked-exl3-2p5bpw-mcg-2xspark": {
        "type": "EXL3 2.5bpw mcg + 6bpw dense",
        "weight_gib": 175.33,
        "disk_gib": 364.18,
        "params": "763B",
        "note": "175.35 GiB EXL3 2.5bpw + 188.83 GiB packed Engram",
    },
    "dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra": {
        "type": "EXL3 2.5bpw mcg + 6bpw dense",
        "weight_gib": 175.33,
        "disk_gib": 364.18,
        "params": "763B",
        "note": "175.35 GiB EXL3 2.5bpw + 188.83 GiB packed Engram",
    },
    "dsv41-1214-exl3-2bpw-mcg-m5": {
        "type": "EXL3 2.0bpw mcg + 6bpw dense",
        "weight_gib": 143.69,
        "disk_gib": 332.54,
        "params": "763B",
        "note": "143.71 GiB EXL3 2.0bpw + 188.83 GiB packed Engram",
    },
    "dsv41-1214-exl3-2p5bpw-mcg-m5": {
        "type": "EXL3 2.5bpw mcg + 6bpw dense",
        "weight_gib": 175.33,
        "disk_gib": 364.18,
        "params": "763B",
        "note": "175.35 GiB EXL3 2.5bpw + 188.83 GiB packed Engram",
    },
    "dsv41-1214-exl3-3bpw-mcg-m5": {
        "type": "EXL3 3.0bpw mcg + 6bpw dense",
        "weight_gib": 206.97,
        "disk_gib": 395.82,
        "params": "763B",
        "note": "206.99 GiB EXL3 3.0bpw + 188.83 GiB packed Engram",
    },
    "dsv41-1214-exl3-3bpw-mcg-m5-ultra": {
        "type": "EXL3 3.0bpw mcg + 6bpw dense",
        "weight_gib": 206.97,
        "disk_gib": 395.82,
        "params": "763B",
        "note": "206.99 GiB EXL3 3.0bpw + 188.83 GiB packed Engram",
    },
    "dsv41-1214-exl3-3p5bpw-mcg-m5-ultra": {
        "type": "EXL3 3.5bpw mcg + 6bpw dense",
        "weight_gib": 238.61,
        "disk_gib": 427.46,
        "params": "763B",
        "note": "238.63 GiB EXL3 3.5bpw + 188.83 GiB packed Engram",
    },
    "dsv41-1214-exl3-4bpw-mcg-m5-ultra": {
        "type": "EXL3 4.0bpw mcg + 6bpw dense",
        "weight_gib": 270.00,
        "disk_gib": 458.83,
        "params": "763B",
        "note": "270.0 GiB EXL3 4.0bpw + 188.83 GiB packed Engram",
    },
    "dsv41-1214-keys-gb10": {
        "type": "EXL3 2.92bpw + Keys overlay",
        "weight_gib": None,
        "disk_gib": None,
        "params": "763B",
    },
    "dsv41-abyss1-exl3-m5": {
        "type": "EXL3 3.0bpw mcg + 6bpw dense",
        "weight_gib": 206.97,
        "disk_gib": 395.82,
        "params": "763B",
        "note": "206.99 GiB EXL3 3.0bpw + 188.83 GiB packed Engram",
    },
    # --- Flint 40B ---
    "flint-40b-native-m5": {
        "type": "MLX INT4 (g64)",
        "weight_gib": 21.02,
        "disk_gib": 21.03,
        "params": "40B-A2.5B",
    },
    # --- Gemini Neon (Cloud reference) ---
    "gemini-4-neon": {
        "type": "Cloud API",
        "weight_gib": None,
        "disk_gib": None,
        "params": None,
        "note": "Cloud frontier reference endpoint",
    },
    # --- Gemma 4 ---
    "gemma4-12b-m5": {
        "type": "MLX 4-bit (g64)",
        "weight_gib": 6.28,
        "disk_gib": 7.13,
        "params": "12B",
        "note": "6.31 GiB 4-bit model + 0.82 GiB MTP assistant",
    },
    "gemma4-12b-oq8e-m5": {
        "type": "oQ8e 8-bit (g64)",
        "weight_gib": 11.87,
        "disk_gib": 12.72,
        "params": "12B",
        "note": "11.90 GiB oQ8e 8-bit model + 0.82 GiB MTP assistant",
    },
    "gemma4-31b-m5": {
        "type": "MLX 4-bit (g64)",
        "weight_gib": 17.15,
        "disk_gib": 20.04,
        "params": "31B",
        "note": "17.18 GiB 4-bit model + 2.86 GiB DFlash drafter",
    },
    "gemma4-31b-oq8e-m5": {
        "type": "oQ8e 8-bit (g64)",
        "weight_gib": 31.44,
        "disk_gib": 34.33,
        "params": "31B",
        "note": "31.47 GiB oQ8e 8-bit model + 2.86 GiB DFlash drafter",
    },
    # --- GLM-5.3 ---
    "glm53-derisked-exl3-m5": {
        "type": "EXL3 4.0bpw",
        "weight_gib": 391.59,
        "disk_gib": 396.21,
        "params": "744B",
        "note": "391.63 GiB EXL3 4bpw + 4.58 GiB DFlash2 drafter",
    },
    "glm53-m5": {
        "type": "MLX 4-bit",
        "weight_gib": 169.23,
        "disk_gib": 169.26,
        "params": "321B",
    },
    # --- GLM-5.4 ---
    "glm54-mxfp8-2x-m5-ultra-rdma": {
        "type": "MXFP8 (Official)",
        "weight_gib": 726.65,
        "disk_gib": 726.69,
        "params": "754B",
        "note": "Official lossless MXFP8 UE8M0 1x32 (EP=2 across 2x 512 GB)",
    },
    "glm54-mxfp8-dflash2-2x-m5-ultra-rdma": {
        "type": "MXFP8 (Official)",
        "weight_gib": 726.65,
        "disk_gib": 730.27,
        "params": "754B",
        "note": "726.69 GiB Official MXFP8 + 3.58 GiB DFlash2 drafter",
    },
    "glm54-exl3-2p0bpw-dense3bpw-dflash2-m5-ultra": {
        "type": "EXL3 2.0bpw + 3bpw dense (mcg)",
        "weight_gib": 184.20,
        "disk_gib": 187.82,
        "params": "754B",
        "note": "184.24 GiB EXL3 checkpoint + 3.58 GiB DFlash2 drafter",
    },
    "glm54-exl3-2p08bpw-m5-ultra": {
        "type": "EXL3 2.08bpw mixed",
        "weight_gib": 192.72,
        "disk_gib": 192.72,
        "params": "754B",
        "note": "192.72 GiB weights (197.9 GiB wired at idle)",
    },
    "glm54-exl3-2p5bpw-dense4bpw-dflash2-m5-ultra": {
        "type": "EXL3 2.5bpw + 4bpw dense (mul1)",
        "weight_gib": None,
        "disk_gib": None,
        "params": "754B",
        "note": "Loop-weighted 2.0/2.5/3.0bpw MoE + 4bpw dense + 3.58 GiB DFlash2",
    },
    "glm54-exl3-4p00bpw-m5-ultra": {
        "type": "EXL3 4.00bpw",
        "weight_gib": 356.97,
        "disk_gib": 356.97,
        "params": "754B",
        "note": "356.97 GiB weights (362.2 GiB wired at idle)",
    },
    "glm54-fitq2-1p85bpw-m5-ultra": {
        "type": "FITQ 2.0 1.85bpw mixed",
        "weight_gib": 176.35,
        "disk_gib": 176.35,
        "params": "754B",
        "note": "176.35 GiB FITQ 2.0 weights (~216 GiB wired with 1M Q4 KV)",
    },
    "glm54-fitq2-2p0bpw-dense3bpw-dflash2-m5-ultra": {
        "type": "FITQ 2.0 2.0bpw + 3bpw dense",
        "weight_gib": 184.07,
        "disk_gib": 187.72,
        "params": "754B",
        "note": "184.14 GiB FITQ 2.0 checkpoint + 3.58 GiB DFlash2 drafter",
    },
    # --- Hy4-flash ---
    "hy4-flash-exl3-2p5bpw-m5": {
        "type": "EXL3 2.5bpw (mul1)",
        "weight_gib": 110.41,
        "disk_gib": 110.44,
        "params": "220B",
    },
    "hy4-flash-exl3-2p5bpw-dense4bpw-m5": {
        "type": "EXL3 2.5bpw + 4bpw dense",
        "weight_gib": 109.14,
        "disk_gib": 109.17,
        "params": "220B",
    },
    "hy4-flash-exl3-3p5bpw-m5": {
        "type": "EXL3 3.5bpw (mul1)",
        "weight_gib": 128.53,
        "disk_gib": 128.64,
        "params": "220B",
    },
    "hy4-flash-exl3-3p5bpw-dense4bpw-m5": {
        "type": "EXL3 3.5bpw + 4bpw dense",
        "weight_gib": 126.44,
        "disk_gib": 126.47,
        "params": "220B",
    },
    "hy4-flash-exl3-4bpw-dense4bpw-m5": {
        "type": "EXL3 4.0bpw + 4bpw dense",
        "weight_gib": 135.08,
        "disk_gib": 135.11,
        "params": "220B",
    },
    # --- Hy4.1-flash ---
    "hy41-flash-bf16-4x-dgx-spark-roce": {
        "type": "BF16 (Official)",
        "weight_gib": 292.30,
        "disk_gib": 410.29,
        "params": "220.3B",
        "note": "292.3 GiB BF16 backbone/ViT/DFly2.1 (TP=4) + 118.0 GiB O_DIRECT Engram",
    },
    "hy41-flash-bf16-m5-ultra-512": {
        "type": "BF16 (Official)",
        "weight_gib": 292.30,
        "disk_gib": 410.29,
        "params": "220.3B",
        "note": "292.3 GiB resident BF16 + 118.0 GiB NVMe lazy-mmap Engram",
    },
    "hy41-flash-exl3-2p5bpw-dense4bpw-1x-dgx-spark": {
        "type": "EXL3 2.5bpw + 4-bit dense",
        "weight_gib": 86.75,
        "disk_gib": 86.78,
        "params": "220.3B",
        "note": "49.87 GiB backbone/MoE/ViT/DFly2.1 + 36.88 GiB resident 4-bit Engram",
    },
    "hy41-flash-exl3-2p5bpw-dense4bpw-2x-dgx-spark-roce": {
        "type": "EXL3 2.5bpw + 4-bit dense",
        "weight_gib": 86.75,
        "disk_gib": 86.78,
        "params": "220.3B",
        "note": "49.87 GiB backbone/MoE/ViT/DFly2.1 + 36.88 GiB resident 4-bit Engram",
    },
    "hy41-flash-exl3-2p5bpw-dense4bpw-m5-ultra-256": {
        "type": "EXL3 2.5bpw + 4-bit dense",
        "weight_gib": 86.75,
        "disk_gib": 86.78,
        "params": "220.3B",
        "note": "49.87 GiB backbone/MoE/ViT/DFly2.1 + 36.88 GiB resident 4-bit Engram",
    },
    "hy41-flash-exl3-2p5bpw-dense4bpw-m5-ultra-512": {
        "type": "EXL3 2.5bpw + 4-bit dense",
        "weight_gib": 86.75,
        "disk_gib": 86.78,
        "params": "220.3B",
        "note": "49.87 GiB backbone/MoE/ViT/DFly2.1 + 36.88 GiB resident 4-bit Engram",
    },
    "hy41-flash-fitq2-2p5bpw-dense4bpw-1x-dgx-spark": {
        "type": "FITQ 2.0 2.5bpw + 4-bit dense",
        "weight_gib": 86.76,
        "disk_gib": 86.82,
        "params": "220.3B",
        "note": "49.88 GiB backbone/MoE/ViT/DFly2.1 + 36.88 GiB resident 4-bit Engram",
    },
    "hy41-flash-fitq2-2p5bpw-dense4bpw-2x-dgx-spark-roce": {
        "type": "FITQ 2.0 2.5bpw + 4-bit dense",
        "weight_gib": 86.76,
        "disk_gib": 86.82,
        "params": "220.3B",
        "note": "49.88 GiB backbone/MoE/ViT/DFly2.1 + 36.88 GiB resident 4-bit Engram",
    },
    "hy41-flash-fitq2-2p5bpw-dense4bpw-m5-ultra-256": {
        "type": "FITQ 2.0 2.5bpw + 4-bit dense",
        "weight_gib": 86.76,
        "disk_gib": 86.82,
        "params": "220.3B",
        "note": "49.88 GiB backbone/MoE/ViT/DFly2.1 + 36.88 GiB resident 4-bit Engram",
    },
    # --- Ideogram-4.6-Dev ---
    "ideogram-4.6-dev-bf16-m5": {
        "type": "BF16 (Official)",
        "weight_gib": 35.34,
        "disk_gib": 35.37,
        "params": "9.3B + 8B TE",
        "note": "Qwen3-VL-8B TE + 34L DiT + Flux.2 2D VAE",
    },
    # --- Inkling-2-Small ---
    "inkling-2-small-derisked-gb10": {
        "type": "EXL3 2.55bpw",
        "weight_gib": 187.07,
        "disk_gib": 187.09,
        "params": None,
    },
    # --- LLaDA3.0-Air-Preview ---
    "llada3-air-preview-bf16-m5-ultra-512": {
        "type": "BF16 (Official)",
        "weight_gib": 232.62,
        "disk_gib": 232.64,
        "params": "124.9B",
    },
    # --- Ling-3.2-flash ---
    "ling-32-flash-exl3-3bpw-mcg-sw4-m5": {
        "type": "EXL3 3.0bpw (mcg-sw4)",
        "weight_gib": 238.86,
        "disk_gib": 241.08,
        "params": "573B",
        "note": "238.90 GiB EXL3 3.0bpw + 2.18 GiB DFlash2 drafter",
    },
    # --- Ling-3.3-flash ---
    "ling-33-flash-fp8-2x-m5-ultra-rdma": {
        "type": "FP8 (Official)",
        "weight_gib": 527.76,
        "disk_gib": 527.79,
        "params": "564.5B",
    },
    "ling-33-flash-fp8-dspark-2x-m5-ultra-rdma": {
        "type": "FP8 (Official)",
        "weight_gib": 527.76,
        "disk_gib": 539.76,
        "params": "564.5B",
        "note": "527.79 GiB Official FP8 + 11.97 GiB BF16 DSpark drafter",
    },
    "ling-33-flash-exl3-2p5bpw-dense4bpw-dspark-2x-dgx-spark-roce": {
        "type": "EXL3 2.5bpw + 4bpw dense",
        "weight_gib": 171.22,
        "disk_gib": 183.23,
        "params": "564.5B",
        "note": "171.26 GiB EXL3 checkpoint + 11.97 GiB BF16 DSpark drafter",
    },
    "ling-33-flash-exl3-2p5bpw-dense4bpw-dspark-m5-ultra-512": {
        "type": "EXL3 2.5bpw + 4bpw dense",
        "weight_gib": 171.22,
        "disk_gib": 183.23,
        "params": "564.5B",
        "note": "171.26 GiB EXL3 checkpoint + 11.97 GiB BF16 DSpark drafter",
    },
    "ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce": {
        "type": "EXL3 2.5bpw (FP8 backbone)",
        "weight_gib": 178.08,
        "disk_gib": 190.09,
        "params": "564.5B",
        "note": "178.12 GiB EXL3 checkpoint + 11.97 GiB BF16 DSpark drafter",
    },
    "ling-33-flash-exl3-2p5bpw-dspark-4x-dgx-spark-roce": {
        "type": "EXL3 2.5bpw (FP8 backbone)",
        "weight_gib": 178.08,
        "disk_gib": 190.09,
        "params": "564.5B",
        "note": "178.12 GiB EXL3 checkpoint + 11.97 GiB BF16 DSpark drafter",
    },
    "ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512": {
        "type": "EXL3 2.5bpw (FP8 backbone)",
        "weight_gib": 178.08,
        "disk_gib": 190.09,
        "params": "564.5B",
        "note": "178.12 GiB EXL3 checkpoint + 11.97 GiB BF16 DSpark drafter",
    },
    "ling-33-flash-fitq2-2p5bpw-dense4bpw-dspark-2x-dgx-spark-roce": {
        "type": "FITQ 2.0 2.5bpw + 4bpw dense",
        "weight_gib": 171.72,
        "disk_gib": 183.79,
        "params": "564.5B",
        "note": "171.82 GiB FITQ 2.0 checkpoint + 11.97 GiB BF16 DSpark drafter",
    },
    "ling-33-flash-fitq2-2p5bpw-dense4bpw-dspark-m5-ultra-512": {
        "type": "FITQ 2.0 2.5bpw + 4bpw dense",
        "weight_gib": 171.72,
        "disk_gib": 183.79,
        "params": "564.5B",
        "note": "171.82 GiB FITQ 2.0 checkpoint + 11.97 GiB BF16 DSpark drafter",
    },
    "ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce": {
        "type": "FITQ 2.0 2.5bpw (FP8 backbone)",
        "weight_gib": 177.92,
        "disk_gib": 189.98,
        "params": "564.5B",
        "note": "178.01 GiB FITQ 2.0 checkpoint + 11.97 GiB BF16 DSpark drafter",
    },
    "ling-33-flash-fitq2-2p5bpw-dspark-4x-dgx-spark-roce": {
        "type": "FITQ 2.0 2.5bpw (FP8 backbone)",
        "weight_gib": 177.92,
        "disk_gib": 189.98,
        "params": "564.5B",
        "note": "178.01 GiB FITQ 2.0 checkpoint + 11.97 GiB BF16 DSpark drafter",
    },
    "ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512": {
        "type": "FITQ 2.0 2.5bpw (FP8 backbone)",
        "weight_gib": 177.92,
        "disk_gib": 189.98,
        "params": "564.5B",
        "note": "178.01 GiB FITQ 2.0 checkpoint + 11.97 GiB BF16 DSpark drafter",
    },
    # --- Magenta RealTime 3 ---
    "magenta-rt3-m5": {
        "type": "BF16 + FP32 Audio (Official)",
        "weight_gib": 9.14,
        "disk_gib": 12.73,
        "params": "2.4B",
        "note": "BF16 Depthformer + FP32 SpectroStream + MusicCoCa",
    },
    # --- MiniMax-M3.1-Flash ---
    "minimax-m31-exl3-m5": {
        "type": "EXL3 3.06bpw",
        "weight_gib": 158.90,
        "disk_gib": 158.90,
        "params": "431B",
        "note": "158.9 GiB EXL3 3.06bpw weights incl. vision tower",
    },
    "minimax-m31-exl3-gb10x2": {
        "type": "EXL3 3.06bpw",
        "weight_gib": 158.90,
        "disk_gib": 158.90,
        "params": "431B",
        "note": "158.9 GiB EXL3 3.06bpw weights incl. vision tower",
    },
    "minimax-m31-mix256k-m5": {
        "type": "MLX mixed 3/4-bit (mix256k)",
        "weight_gib": 189.16,
        "disk_gib": 189.17,
        "params": "431B",
    },
    "minimax-m31-mix34-m5": {
        "type": "MLX mixed 4/3-bit (mix34)",
        "weight_gib": 203.71,
        "disk_gib": 203.72,
        "params": "431B",
    },
    "minimax-m31-nvfp4mix-gb10x2": {
        "type": "NVFP4 + 3-bit refit",
        "weight_gib": None,
        "disk_gib": None,
        "params": "431B",
    },
    "minimax-m31-nvfp4mix-dense4-gb10x2": {
        "type": "NVFP4 + 3-bit refit (4-bit dense)",
        "weight_gib": None,
        "disk_gib": None,
        "params": "431B",
    },
    # --- MOSS-Image-SFT ---
    "moss-image-sft-m5": {
        "type": "BF16 (Official)",
        "weight_gib": 25.33,
        "disk_gib": 25.36,
        "params": "5.1B + TE/VAE",
    },
    # --- Muse-Glimmer-1.5-30B ---
    "muse-glimmer-15-30b-bf16-m5": {
        "type": "BF16 (Official)",
        "weight_gib": 55.46,
        "disk_gib": 60.65,
        "params": "30B",
        "note": "55.49 GiB BF16 model + 5.16 GiB assistant/drafter",
    },
    "muse-glimmer-15-30b-exl3-2p5bpw-mcg-m5": {
        "type": "EXL3 2.5bpw (mcg)",
        "weight_gib": 15.94,
        "disk_gib": 21.13,
        "params": "30B",
        "note": "15.97 GiB EXL3 2.5bpw + 5.16 GiB drafter",
    },
    "muse-glimmer-15-30b-exl3-3bpw-mcg-m5": {
        "type": "EXL3 3.0bpw (mcg)",
        "weight_gib": 17.39,
        "disk_gib": 22.58,
        "params": "30B",
        "note": "17.42 GiB EXL3 3.0bpw + 5.16 GiB drafter",
    },
    "muse-glimmer-15-30b-exl3-3p5bpw-mcg-m5": {
        "type": "EXL3 3.5bpw (mcg)",
        "weight_gib": 18.87,
        "disk_gib": 24.05,
        "params": "30B",
        "note": "18.89 GiB EXL3 3.5bpw + 5.16 GiB drafter",
    },
    "muse-glimmer-15-30b-exl3-4bpw-mcg-m5": {
        "type": "EXL3 4.0bpw (mcg)",
        "weight_gib": 20.32,
        "disk_gib": 25.51,
        "params": "30B",
        "note": "20.35 GiB EXL3 4.0bpw + 5.16 GiB drafter",
    },
    "muse-glimmer-15-30b-exl3-5090": {
        "type": "EXL3 4.0bpw",
        "weight_gib": 16.53,
        "disk_gib": 16.56,
        "params": "30B",
    },
    # --- Nanbeige4.3-33B ---
    "nanbeige43-33b-m5": {
        "type": "BF16 (Official)",
        "weight_gib": 61.69,
        "disk_gib": 61.71,
        "params": "33.1B",
    },
    "nanbeige43-33b-256k-m5": {
        "type": "BF16 (Official)",
        "weight_gib": 61.69,
        "disk_gib": 61.71,
        "params": "33.1B",
    },
    "nanbeige43-33b-bf16draft-m5": {
        "type": "BF16 (Official)",
        "weight_gib": 61.69,
        "disk_gib": 69.03,
        "params": "33.1B",
        "note": "61.71 GiB BF16 model + 7.32 GiB Nanbeige4.1-3B BF16 drafter",
    },
    "nanbeige43-33b-draft-m5": {
        "type": "BF16 (Official)",
        "weight_gib": 61.69,
        "disk_gib": 63.79,
        "params": "33.1B",
        "note": "61.71 GiB BF16 model + 2.08 GiB Nanbeige4.1-3B 4-bit drafter",
    },
    "nanbeige43-33b-mlxdraft-m5": {
        "type": "BF16 (Official)",
        "weight_gib": 61.69,
        "disk_gib": 63.79,
        "params": "33.1B",
        "note": "61.71 GiB BF16 model + 2.08 GiB Nanbeige4.1-3B MLX 4-bit drafter",
    },
    "nanbeige43-33b-int4-m5": {
        "type": "QAT INT4 (g32)",
        "weight_gib": 21.00,
        "disk_gib": 21.02,
        "params": "33.1B",
    },
    "nanbeige43-33b-int4draft-m5": {
        "type": "QAT INT4 (g32)",
        "weight_gib": 21.00,
        "disk_gib": 28.34,
        "params": "33.1B",
        "note": "21.02 GiB QAT INT4 model + 7.32 GiB Nanbeige4.1-3B BF16 drafter",
    },
    "nanbeige43-33b-mlx4-m5": {
        "type": "MLX 4-bit",
        "weight_gib": 17.35,
        "disk_gib": 17.37,
        "params": "33.1B",
    },
    "nanbeige43-33b-4bit-m5": {
        "type": "MLX Affine 4-bit",
        "weight_gib": 17.35,
        "disk_gib": 17.37,
        "params": "33.1B",
    },
    "nanbeige43-33b-mlx8-m5": {
        "type": "MLX 8-bit",
        "weight_gib": 32.77,
        "disk_gib": 32.79,
        "params": "33.1B",
    },
    "nanbeige43-33b-8bit-m5": {
        "type": "MLX Affine 8-bit",
        "weight_gib": 32.77,
        "disk_gib": 32.79,
        "params": "33.1B",
    },
    # --- Mistral 5 Flash (NemoChonk-422B) ---
    "nemochonk-flash-422b-exl3-3bpw-pruned-2xspark": {
        "type": "EXL3 3.0bpw (Pruned)",
        "weight_gib": 138.20,
        "disk_gib": 138.24,
        "params": "422B-A24B",
    },
    "nemochonk-flash-422b-exl3-3bpw-pruned-m5": {
        "type": "EXL3 3.0bpw (Pruned)",
        "weight_gib": 138.20,
        "disk_gib": 138.24,
        "params": "422B-A24B",
    },
    "nemochonk-flash-422b-exl3-4bpw-pruned-2xspark": {
        "type": "EXL3 4.0bpw (Pruned)",
        "weight_gib": 180.51,
        "disk_gib": 180.55,
        "params": "422B-A24B",
    },
    "nemochonk-flash-422b-exl3-4bpw-pruned-m5": {
        "type": "EXL3 4.0bpw (Pruned)",
        "weight_gib": 180.51,
        "disk_gib": 180.55,
        "params": "422B-A24B",
    },
    "nemochonk-flash-422b-mxfp4-m5": {
        "type": "MXFP4 (Official)",
        "weight_gib": 241.00,
        "disk_gib": 241.00,
        "params": "422B-A24B",
        "note": "Official MXFP4 routed experts + lossless LBF11 BF16 dense",
    },
    # --- Mistral 5 Nano Preview (NemoChonk-95B) ---
    "nemochonk-nano-95b-mxfp4-m5": {
        "type": "MXFP4 (Official)",
        "weight_gib": 58.94,
        "disk_gib": 58.98,
        "params": "95B-A7B",
    },
    "nemochonk-nano-95b-derisked-mxfp4-m5": {
        "type": "MXFP4 (DERISKED)",
        "weight_gib": 58.96,
        "disk_gib": 59.00,
        "params": "95B-A7B",
    },
    # --- Nemotron 3.5 Bolt ---
    "nemotron-bolt-5090": {
        "type": "IQ2_XXS / NVFP4 / Q8_0",
        "weight_gib": 24.00,
        "disk_gib": 24.00,
        "params": "74B-A9B",
    },
    # --- Nemotron Cascade 3 30B-A3B ---
    "nemotron-cascade-3-30b-a3b-mlx-4bit-gb10": {
        "type": "MLX 4-bit (g64)",
        "weight_gib": 16.55,
        "disk_gib": 16.57,
        "params": "31.6B-A3B",
    },
    "nemotron-cascade-3-30b-a3b-mlx-8bit-m5": {
        "type": "MLX 8-bit (g64)",
        "weight_gib": 31.26,
        "disk_gib": 31.27,
        "params": "31.6B-A3B",
    },
    # --- Ornith-1.5-122B ---
    "ornith-15-122b-8bit-native-m5": {
        "type": "MLX 8-bit (g64)",
        "weight_gib": 121.68,
        "disk_gib": 121.71,
        "params": "122.6B",
    },
    "ornith-15-122b-exl3-m5": {
        "type": "EXL3 4.0bpw + 8-bit bb",
        "weight_gib": 61.92,
        "disk_gib": 63.69,
        "params": "122.6B",
        "note": "61.96 GiB EXL3 4bpw + 1.73 GiB DFlash2 drafter",
    },
    "ornith-15-122b-obliterated-exl3-m5": {
        "type": "EXL3 4.0bpw + 8-bit bb",
        "weight_gib": 61.92,
        "disk_gib": 63.69,
        "params": "122.6B",
        "note": "61.96 GiB EXL3 4bpw + 1.73 GiB DFlash2 drafter",
    },
    "ornith-15-122b-m5": {
        "type": "MLX 4-bit (g64)",
        "weight_gib": 64.83,
        "disk_gib": 64.86,
        "params": "122.6B",
    },
    "ornith-15-122b-native-m5": {
        "type": "MLX 4-bit (g64)",
        "weight_gib": 64.83,
        "disk_gib": 64.86,
        "params": "122.6B",
    },
    "ornith-15-122b-yarn1m-native-m5": {
        "type": "MLX 4-bit (g64)",
        "weight_gib": 64.83,
        "disk_gib": 64.86,
        "params": "122.6B",
    },
    "127.0.0.1_8888": {
        "type": "MLX 4-bit (g64)",
        "weight_gib": 64.83,
        "disk_gib": 64.86,
        "params": "122.6B",
    },
    "127.0.0.1_8891": {
        "type": "MLX 4-bit (g64)",
        "weight_gib": 64.83,
        "disk_gib": 64.86,
        "params": "122.6B",
    },
    # --- Qwen3.8-27B ---
    "qwen38-27b-5090": {
        "type": "EXL3 4.00bpw",
        "weight_gib": 15.70,
        "disk_gib": 19.31,
        "params": "27.8B",
        "note": "15.73 GiB EXL3 4.00bpw + 3.58 GiB DFlash2 drafter",
    },
    "qwen38-27b-5090-exl3-5": {
        "type": "EXL3 5.00bpw",
        "weight_gib": 18.53,
        "disk_gib": 22.14,
        "params": "27.8B",
        "note": "18.56 GiB EXL3 5.00bpw + 3.58 GiB DFlash2 drafter",
    },
    "qwen38-27b-5090-mlx4": {
        "type": "MLX 4-bit",
        "weight_gib": 14.95,
        "disk_gib": 18.56,
        "params": "27.8B",
        "note": "14.98 GiB MLX 4-bit + 3.58 GiB DFlash2 drafter",
    },
    "qwen38-27b-5090-bf16prompt": {
        "type": "MLX 4-bit",
        "weight_gib": 14.95,
        "disk_gib": 18.56,
        "params": "27.8B",
        "note": "14.98 GiB MLX 4-bit + 3.58 GiB DFlash2 drafter",
    },
    "qwen38-27b-5090-mlx5": {
        "type": "MLX 5-bit",
        "weight_gib": 18.08,
        "disk_gib": 21.69,
        "params": "27.8B",
        "note": "18.11 GiB MLX 5-bit + 3.58 GiB DFlash2 drafter",
    },
    "qwen38-27b-5090-mlx6": {
        "type": "MLX 6-bit",
        "weight_gib": 21.21,
        "disk_gib": 24.82,
        "params": "27.8B",
        "note": "21.24 GiB MLX 6-bit + 3.58 GiB DFlash2 drafter",
    },
    "qwen38-27b-5090-nvfp4": {
        "type": "NVFP4 (ModelOpt)",
        "weight_gib": 20.42,
        "disk_gib": 24.02,
        "params": "27.8B",
        "note": "20.44 GiB NVFP4 + 3.58 GiB DFlash2 drafter",
    },
    "qwen38-27b-exl3-4bpw-m5": {
        "type": "EXL3 4.00bpw",
        "weight_gib": 15.70,
        "disk_gib": 19.31,
        "params": "27.8B",
        "note": "15.73 GiB EXL3 4.00bpw + 3.58 GiB DFlash2 drafter",
    },
    "qwen38-27b-m5": {
        "type": "MLX 4-bit",
        "weight_gib": 14.95,
        "disk_gib": 18.56,
        "params": "27.8B",
        "note": "14.98 GiB MLX 4-bit + 3.58 GiB DFlash2 drafter",
    },
    "qwen38-cybersec-m5": {
        "type": "BF16 (Official)",
        "weight_gib": 51.75,
        "disk_gib": 51.77,
        "params": "27.8B",
    },
    # --- Qwen3.8-Flash-Next ---
    "qwen38-flashnext-exl3-4bpw-v3-m5": {
        "type": "EXL3 4.0bpw (v3)",
        "weight_gib": 71.64,
        "disk_gib": 120.48,
        "params": "180B",
        "note": "71.64 GiB GPU weights + 47.68 GiB mmap'd PLE + 1.12 GiB DFlash2",
    },
    "qwen38-flashnext-uncensored-exl3-m5": {
        "type": "EXL3 4.0bpw (v3)",
        "weight_gib": 71.64,
        "disk_gib": 120.48,
        "params": "180B",
        "note": "71.64 GiB GPU weights + 47.68 GiB mmap'd PLE + 1.12 GiB DFlash2",
    },
    "qwen38-flashnext-mlx6bit-m5": {
        "type": "MLX 6-bit (g32)",
        "weight_gib": 147.22,
        "disk_gib": 147.25,
        "params": "180B",
    },
    "qwen38-flashnext-vision-m5": {
        "type": "MLX 6-bit (g32)",
        "weight_gib": 147.22,
        "disk_gib": 147.25,
        "params": "180B",
    },
    "qwen38-int4mixed": {
        "type": "INT4-Mixed (AutoRound)",
        "weight_gib": 118.79,
        "disk_gib": 118.82,
        "params": "180B",
    },
    # --- Qwen4-35B-A3B ---
    "cyber-frost-35b-nvfp4-5090": {
        "type": "NVFP4 (ModelOpt)",
        "weight_gib": 25.33,
        "disk_gib": 44.45,
        "params": "35B-A3B",
        "note": "25.33 GiB active GPU weights + 19.07 GiB FP8 PLE in host RAM",
    },
    "cyber-frost-35b-nvfp4-5090-dflash2": {
        "type": "NVFP4 (ModelOpt)",
        "weight_gib": 25.33,
        "disk_gib": 45.19,
        "params": "35B-A3B",
        "note": "25.33 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2",
    },
    "qwen4-35b-a3b-exl3-5090": {
        "type": "EXL3 4.0bpw",
        "weight_gib": 22.85,
        "disk_gib": 61.77,
        "params": "35B-A3B",
        "note": "22.85 GiB GPU weights + 38.15 GiB mmap'd BF16 PLE + 0.74 GiB DFlash2",
    },
    "qwen4-35b-a3b-exl3-m5": {
        "type": "EXL3 4.0bpw (v2)",
        "weight_gib": 22.85,
        "disk_gib": 61.77,
        "params": "35B-A3B",
        "note": "22.85 GiB GPU weights + 38.15 GiB mmap'd BF16 PLE + 0.74 GiB DFlash2",
    },
    "qwen4-35b-a3b-exl3-8bpw-m5": {
        "type": "EXL3 8.0bpw",
        "weight_gib": 37.86,
        "disk_gib": 57.70,
        "params": "35B-A3B",
        "note": "37.86 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2",
    },
    "qwen4-35b-a3b-fitq2-3bpw-mixed-5090": {
        "type": "FITQ 2.0 3.0bpw mixed",
        "weight_gib": 13.72,
        "disk_gib": 55.06,
        "params": "35B-A3B",
        "note": "13.72 GiB active GPU weights + 41.3 GiB mmap'd BF16 PLE",
    },
    "qwen4-35b-a3b-fitq2-3bpw-mixed-m5": {
        "type": "FITQ 2.0 3.0bpw mixed",
        "weight_gib": 13.72,
        "disk_gib": 55.06,
        "params": "35B-A3B",
        "note": "13.72 GiB active GPU weights + 41.3 GiB mmap'd BF16 PLE",
    },
    "qwen4-35b-a3b-fitq2-4bpw-5090": {
        "type": "FITQ 2.0 4.0bpw (fq4)",
        "weight_gib": 19.68,
        "disk_gib": 61.03,
        "params": "35B-A3B",
        "note": "19.68 GiB active GPU weights + 41.3 GiB mmap'd BF16 PLE",
    },
    "qwen4-35b-a3b-fitq2-4bpw-m5": {
        "type": "FITQ 2.0 4.0bpw (fq4)",
        "weight_gib": 19.68,
        "disk_gib": 61.03,
        "params": "35B-A3B",
        "note": "19.68 GiB active GPU weights + 41.3 GiB mmap'd BF16 PLE",
    },
    "qwen4-35b-abliterated-v1-exl3-2bpw-ios-m5": {
        "type": "EXL3 2.0bpw + Q4 (iOS)",
        "weight_gib": 9.74,
        "disk_gib": 29.79,
        "params": "35B-A3B",
        "note": "9.74 GiB GPU weights (Q4 bb + EXL3 2bpw + ViT) + 19.07 GiB FP8 PLE",
    },
    "qwen4-35b-abliterated-v1-exl3-2p5bpw-ios-m5": {
        "type": "EXL3 2.5bpw + Q4 (iOS)",
        "weight_gib": 11.61,
        "disk_gib": 31.66,
        "params": "35B-A3B",
        "note": "11.61 GiB GPU weights (Q4 bb + EXL3 2.5bpw + ViT) + 19.07 GiB FP8 PLE",
    },
    "qwen4-35b-abliterated-v1-exl3-5090": {
        "type": "EXL3 4.0bpw",
        "weight_gib": 22.86,
        "disk_gib": 42.69,
        "params": "35B-A3B",
        "note": "22.86 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2",
    },
    "qwen4-35b-abliterated-v1-exl3-m5": {
        "type": "EXL3 4.0bpw",
        "weight_gib": 22.86,
        "disk_gib": 42.69,
        "params": "35B-A3B",
        "note": "22.86 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2",
    },
    "qwen4-35b-fitq2-3bpw-ios-m5": {
        "type": "FITQ 2.0 3.0bpw (iOS)",
        "weight_gib": 13.55,
        "disk_gib": 34.38,
        "params": "35B-A3B",
        "note": "13.55 GiB GPU weights + 19.07 GiB FP8 PLE",
    },
    "qwen4-35b-obliterated-exl3-3p5bpw-5090": {
        "type": "EXL3 3.5bpw",
        "weight_gib": 20.06,
        "disk_gib": 39.89,
        "params": "35B-A3B",
        "note": "EXL3 3.5bpw GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2",
    },
    "qwen4-35b-obliterated-exl3-5090": {
        "type": "EXL3 4.0bpw",
        "weight_gib": 21.26,
        "disk_gib": 41.09,
        "params": "35B-A3B",
        "note": "21.26 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2",
    },
    "qwen4-35b-obliterated-exl3-m5": {
        "type": "EXL3 4.0bpw",
        "weight_gib": 21.26,
        "disk_gib": 41.09,
        "params": "35B-A3B",
        "note": "21.26 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2",
    },
    "qwen4-35b-obliterated-exl3-8bpw-m5": {
        "type": "EXL3 8.0bpw",
        "weight_gib": 36.26,
        "disk_gib": 56.10,
        "params": "35B-A3B",
        "note": "36.26 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2",
    },
    "qwen4-unfiltered-exl3-4bpw-5090": {
        "type": "EXL3 4.0bpw",
        "weight_gib": 21.26,
        "disk_gib": 41.09,
        "params": "35B-A3B",
        "note": "21.26 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2",
    },
    "qwen4-unfiltered-exl3-4bpw-m5": {
        "type": "EXL3 4.0bpw",
        "weight_gib": 21.26,
        "disk_gib": 41.09,
        "params": "35B-A3B",
        "note": "21.26 GiB GPU weights + 19.07 GiB FP8 PLE + 0.74 GiB DFlash2",
    },
    # --- Ripple-65B-Preview ---
    "ripple-65b-m5": {
        "type": "BF16 (Official)",
        "weight_gib": 120.67,
        "disk_gib": 120.67,
        "params": "64.8B",
    },
    "ripple-65b-dflash2-m5": {
        "type": "BF16 (Official)",
        "weight_gib": 120.67,
        "disk_gib": 128.19,
        "params": "64.8B",
        "note": "120.67 GiB BF16 model + 7.52 GiB DFlash2 drafter",
    },
    "ripple-65b-nvfp4-m5": {
        "type": "NVFP4 MLPs + BF16 attn",
        "weight_gib": 53.28,
        "disk_gib": 53.29,
        "params": "64.8B",
    },
    "ripple-65b-nvfp4-dflash2-m5": {
        "type": "NVFP4 MLPs + BF16 attn",
        "weight_gib": 53.28,
        "disk_gib": 60.81,
        "params": "64.8B",
        "note": "53.29 GiB NVFP4 model + 7.52 GiB DFlash2 drafter",
    },
    # --- Spark-X2.6-4B ---
    "spark-x26-4b-m5": {
        "type": "BF16 (Official)",
        "weight_gib": 7.66,
        "disk_gib": 7.67,
        "params": "4.1B",
    },
    "spark-x26-4b-8bit-m5": {
        "type": "MLX 8-bit",
        "weight_gib": 4.07,
        "disk_gib": 4.08,
        "params": "4.1B",
        "note": "MLX affine 8-bit conversion of 4.1B checkpoint",
    },
    "spark-x26-4b-4090": {
        "type": "MLX 8-bit",
        "weight_gib": 4.07,
        "disk_gib": 4.08,
        "params": "4.1B",
    },
    "spark-x26-4b-5090": {
        "type": "MLX 8-bit",
        "weight_gib": 4.07,
        "disk_gib": 4.08,
        "params": "4.1B",
    },
    # --- Step-5-Preview ---
    "step5-m5": {
        "type": "MLX 2-bit experts + 8-bit rest",
        "weight_gib": 167.00,
        "disk_gib": 167.00,
        "params": "604B",
    },
    # --- Unlimited-OCR-2 ---
    "unlimited-ocr-2-4080": {
        "type": "BF16 (Official)",
        "weight_gib": 6.23,
        "disk_gib": 6.40,
        "params": "3.3B",
    },
    "unlimited-ocr-2-5090": {
        "type": "BF16 (Official)",
        "weight_gib": 6.23,
        "disk_gib": 6.40,
        "params": "3.3B",
    },
    "unlimited-ocr-2-gb10": {
        "type": "BF16 (Official)",
        "weight_gib": 6.23,
        "disk_gib": 6.40,
        "params": "3.3B",
    },
    "unlimited-ocr-2-m5": {
        "type": "BF16 (Official)",
        "weight_gib": 6.23,
        "disk_gib": 6.40,
        "params": "3.3B",
    },
    # --- ZONOS3 Mini ---
    "zonos3-mini-5090": {
        "type": "FP32 / BF16 (Official)",
        "weight_gib": 30.44,
        "disk_gib": 30.49,
        "params": "0.9B + codecs",
    },
    "zonos3-mini-m5": {
        "type": "FP32 / BF16 (Official)",
        "weight_gib": 30.44,
        "disk_gib": 30.49,
        "params": "0.9B + codecs",
    },
}

# Prefix patterns for targets sharing the same verified checkpoint (e.g. GLM-5.3 EXL3 Sparks variants,
# Qwen3.8-27B early snapshots, Hy4.1-flash 3.0bpw variants).
VERIFIED_PREFIXES: list[tuple[str, dict[str, Any]]] = [
    (
        "glm53-exl3-gb10-dflash2",
        {
            "type": "EXL3 4.0bpw",
            "weight_gib": 163.58,
            "disk_gib": 165.83,
            "params": "321B",
            "note": "163.65 GiB EXL3 4bpw + 2.18 GiB DFlash2 drafter",
        },
    ),
    (
        "glm53-exl3-gb10",
        {
            "type": "EXL3 4.0bpw",
            "weight_gib": 163.58,
            "disk_gib": 163.65,
            "params": "321B",
        },
    ),
    (
        "glm53-exl3-sparks",
        {
            "type": "EXL3 4.0bpw",
            "weight_gib": 163.58,
            "disk_gib": 163.65,
            "params": "321B",
        },
    ),
    (
        "q27-",
        {
            "type": "MLX 4-bit",
            "weight_gib": 14.95,
            "disk_gib": 18.56,
            "params": "27.8B",
            "note": "14.98 GiB MLX 4-bit + 3.58 GiB DFlash2 drafter",
        },
    ),
    (
        "qwen38-27b-5090-",
        {
            "type": "MLX 4-bit",
            "weight_gib": 14.95,
            "disk_gib": 18.56,
            "params": "27.8B",
            "note": "14.98 GiB MLX 4-bit + 3.58 GiB DFlash2 drafter",
        },
    ),
    (
        "hy41-flash-exl3-3bpw-dense4bpw",
        {"type": "EXL3 3.0bpw + 4-bit dense", "weight_gib": None, "disk_gib": None, "params": "220.3B"},
    ),
    (
        "hy41-flash-exl3-3bpw-dense6bpw",
        {"type": "EXL3 3.0bpw + 6-bit dense", "weight_gib": None, "disk_gib": None, "params": "220.3B"},
    ),
    (
        "hy41-flash-exl3-3bpw-dense8bpw",
        {"type": "EXL3 3.0bpw + 8-bit dense", "weight_gib": None, "disk_gib": None, "params": "220.3B"},
    ),
    (
        "hy41-flash-exl3-3bpw",
        {"type": "EXL3 3.0bpw (BF16 dense)", "weight_gib": None, "disk_gib": None, "params": "220.3B"},
    ),
    (
        "hy41-flash-fitq2-3bpw-dense6bpw",
        {"type": "FITQ 2.0 3.0bpw + 6-bit dense", "weight_gib": None, "disk_gib": None, "params": "220.3B"},
    ),
    (
        "hy41-flash-fitq2-3bpw",
        {"type": "FITQ 2.0 3.0bpw (BF16 dense)", "weight_gib": None, "disk_gib": None, "params": "220.3B"},
    ),
]


def format_gib(val: float | None, decimals: int = 1) -> str:
    """Format a GiB value cleanly (e.g. ``292.3 GiB``, ``86.8 GiB``, ``6.2 GiB``)."""
    if val is None:
        return "-"
    v = float(val)
    if v < 10.0:
        return f"{v:.2f} GiB" if decimals >= 1 and abs(v - round(v, 1)) >= 0.03 else f"{v:.1f} GiB"
    if v >= 1000.0:
        return f"{v:,.0f} GiB"
    return f"{v:.{decimals}f} GiB"


def format_gib_range(lo: float | None, hi: float | None) -> str:
    """Format a min..max GiB span for model-level summaries."""
    if lo is None and hi is None:
        return "-"
    if lo is None:
        return format_gib(hi)
    if hi is None or abs(hi - lo) < 0.15:
        return format_gib(lo)
    return f"{lo:.1f}-{hi:.1f} GiB"


def classify_weight_kind(type_label: str) -> str:
    low = (type_label or "").lower()
    if "cloud" in low or "api" in low:
        return "cloud"
    if "fitq" in low or "fq2" in low or "fq3" in low or "fq4" in low:
        return "fitq2"
    if "exl3" in low:
        return "exl3"
    if "official" in low or "lossless" in low:
        return "official"
    if "nvfp4" in low or "mxfp4" in low or "fp4" in low:
        return "nvfp4"
    if "mxfp8" in low or re.search(r"\b(?:bf16|fp8|fp16|fp32)\b", low):
        if "mlx" not in low and "int4" not in low and "iq2" not in low:
            return "official"
    if "mlx" in low or "oq8" in low or "affine" in low:
        return "mlx"
    if "int4" in low or "qat" in low or "iq2" in low or "q4" in low or "q8" in low:
        return "int4"
    return "other"


def shorten_weight_type(type_label: str) -> str:
    """Return a concise pill label for tight table cells and OG cards."""
    s = (type_label or "").strip()
    if not s:
        return "Unknown"
    low = s.lower()
    if "cloud" in low:
        return "Cloud API"
    # Official lossless checkpoints
    if "mxfp8" in low:
        return "MXFP8"
    if "mxfp4" in low and ("official" in low or "derisked" in low):
        return "MXFP4"
    if re.search(r"\bfp8\b", low) and "official" in low:
        return "FP8"
    if re.search(r"\bbf16\b", low) and ("official" in low or "fp32" in low):
        return "BF16"
    if re.search(r"\bfp32\b", low) and "official" in low:
        return "FP32"
    # FITQ 2.0
    if "fitq" in low:
        m = re.search(r"(\d+(?:\.\d+)?)\s*bpw", low)
        if m:
            bpw = m.group(1).rstrip("0").rstrip(".") if "." in m.group(1) and m.group(1).endswith("00") else m.group(1)
            return f"FITQ2 {bpw}bpw"
        return "FITQ 2.0"
    # EXL3
    if "exl3" in low:
        m = re.search(r"(\d+(?:\.\d+)?)\s*bpw", low)
        if m:
            bpw = m.group(1).rstrip("0").rstrip(".") if "." in m.group(1) and m.group(1).endswith("00") else m.group(1)
            return f"EXL3 {bpw}bpw"
        return "EXL3"
    # NVFP4 / MXFP4
    if "nvfp4" in low:
        return "NVFP4 mix" if ("3-bit" in low or "refit" in low or "iq2" in low) else "NVFP4"
    if "mxfp4" in low:
        return "MXFP4"
    # oQ8e / MLX / INT4
    if "oq8e" in low:
        return "oQ8e 8-bit"
    if "int4-mixed" in low:
        return "INT4-Mixed"
    if "qat" in low and "int4" in low:
        return "QAT INT4"
    if "mlx" in low or "affine" in low:
        m_mix = re.search(r"(\d+/\d+-bit)", low)
        if m_mix:
            return f"MLX {m_mix.group(1)}"
        m_bits = re.search(r"(\d+)\s*-?\s*bit", low)
        if m_bits:
            return f"MLX {m_bits.group(1)}-bit"
        if "int4" in low:
            return "MLX INT4"
        return "MLX"
    if "iq2" in low:
        return "IQ2 / NVFP4"
    if re.search(r"\bbf16\b", low):
        return "BF16"
    return s[:18]


def infer_weight_type(target: str, model_name: str, description: str = "", engine: str = "") -> str:
    """Infer a clear weight/quantization type label from target metadata."""
    hay = f"{model_name} {description} {target} {engine}"
    low = hay.lower()

    if "cloud" in low or "gemini" in low or target == "gemini-4-neon":
        return "Cloud API"

    # Official lossless weights
    is_official = "official weights" in low or "lossless" in low or "as released" in low or "as published" in low
    if "mxfp8" in low:
        return "MXFP8 (Official)" if is_official else "MXFP8"
    if "fitq" in low:
        m = re.search(r"(\d+(?:\.\d+)?)\s*bpw", low)
        dm = re.search(r"(?:dense\s*(\d+(?:\.\d+)?)\s*(?:bpw|-?bit)|(\d+)-?bit\s+(?:mlx\s+affine\s+)?backbone)", low)
        bpw = f" {m.group(1)}bpw" if m else ""
        dense = ""
        if dm:
            dval = dm.group(1) or dm.group(2)
            dense = f" + {dval}bpw dense" if dm.group(1) else f" + {dval}-bit dense"
        elif "mixed" in low:
            dense = " mixed"
        return f"FITQ 2.0{bpw}{dense}"
    if "exl3" in low:
        m = re.search(r"(\d+(?:\.\d+)?)\s*bpw", low)
        dm = re.search(r"(?:dense\s*(\d+(?:\.\d+)?)\s*(?:bpw|-?bit)|(\d+)-?bit\s+(?:mlx\s+affine\s+)?backbone)", low)
        bpw = f" {m.group(1)}bpw" if m else ""
        dense = ""
        if dm:
            dval = dm.group(1) or dm.group(2)
            dense = f" + {dval}bpw dense" if dm.group(1) else f" + {dval}-bit dense"
        return f"EXL3{bpw}{dense}"
    if "nvfp4" in low:
        if "iq2" in low:
            return "IQ2_XXS / NVFP4 / Q8_0"
        if "3-bit" in low or "refit" in low:
            return "NVFP4 + 3-bit refit"
        return "NVFP4"
    if "mxfp4" in low:
        return "MXFP4 (Official)" if is_official else "MXFP4"
    if "oq8e" in low:
        return "oQ8e 8-bit"
    if "int4-mixed" in low or "autoround" in low:
        return "INT4-Mixed (AutoRound)"
    if "qat" in low and "int4" in low:
        return "QAT INT4"
    if "mlx" in low or "affine" in low:
        m_mix = re.search(r"(\d+/\d+-bit)", low)
        if m_mix:
            return f"MLX {m_mix.group(1)}"
        m_bits = re.search(r"(\d+)\s*-?\s*bit", low)
        if m_bits:
            return f"MLX {m_bits.group(1)}-bit"
        if "int4" in low:
            return "MLX INT4"
        return "MLX"
    if re.search(r"\bfp8\b", low) and "fp8 kv" not in low:
        return "FP8 (Official)" if is_official else "FP8"
    if re.search(r"\bbf16\b", low) and "bf16 kv" not in low:
        return "BF16 (Official)" if is_official else "BF16"
    if re.search(r"\bfp32\b", low):
        return "FP32 (Official)" if is_official else "FP32"
    return "Unknown"


def _parse_sizes_from_text(description: str, model_name: str = "") -> tuple[float | None, float | None, str | None]:
    """Parse explicit weight/disk GiB sizes and parameter counts written in future target descriptions."""
    desc = description or ""
    # Pattern 1: "55.06 GiB on disk, 13.72 GiB active GPU weights"
    m_pair = re.search(
        r"(\d+(?:\.\d+)?)\s*GiB\s+on\s+disk[^.;\)]{0,24}?(\d+(?:\.\d+)?)\s*GiB\s+(?:active|resident|gpu)",
        desc,
        re.IGNORECASE,
    )
    if m_pair:
        return float(m_pair.group(2)), float(m_pair.group(1)), None
    # Pattern 2: "13.72 GiB active GPU weights, 55.06 GiB on disk"
    m_pair2 = re.search(
        r"(\d+(?:\.\d+)?)\s*GiB\s+(?:active|resident|gpu)[^.;\)]{0,24}?(\d+(?:\.\d+)?)\s*GiB\s+on\s+disk",
        desc,
        re.IGNORECASE,
    )
    if m_pair2:
        return float(m_pair2.group(1)), float(m_pair2.group(2)), None
    # Pattern 3: explicit checkpoint size like ", 171.26 GiB," or "(232.63 GiB," or "86.75 GiB total"
    # Ignore KV/cache/RAM specs ("16 GiB prompt cache", "512 GB unified", "256 GB", "128 GB").
    m_single = re.search(
        r"(?<!cache\s)(?<!kv\s)\b(\d+(?:\.\d+)?)\s*GiB\b(?!\s*(?:prompt|kv|cache|wired|ram|vram|unified|free|/rank))",
        desc,
        re.IGNORECASE,
    )
    w_gib = float(m_single.group(1)) if m_single else None
    # Parameter count like "220.26B total" or "35B-A3B" or "754B" or "1.1T"
    m_p = re.search(r"\b(\d+(?:\.\d+)?[TB](?:-A\d+(?:\.\d+)?B)?)\b", f"{model_name} {desc}")
    params = m_p.group(1) if m_p else None
    return w_gib, w_gib, params


def _coerce_float(val: Any) -> float | None:
    if val is None or isinstance(val, bool):
        return None
    if isinstance(val, (int, float)):
        return round(float(val), 2)
    s = str(val).strip()
    if not s:
        return None
    m = re.match(r"^~?\s*(\d+(?:\.\d+)?)\s*(GiB|GB|TiB|TB|MiB|MB)?$", s, re.IGNORECASE)
    if not m:
        return None
    num = float(m.group(1))
    unit = (m.group(2) or "GiB").lower()
    if unit in ("tib",):
        num *= 1024.0
    elif unit in ("tb",):
        num *= 1000.0 / 1.073741824
    elif unit in ("gb",):
        num /= 1.073741824
    elif unit in ("mib",):
        num /= 1024.0
    elif unit in ("mb",):
        num /= 1073.741824
    return round(num, 2)


def resolve_weights(
    target: str,
    *,
    model_name: str = "",
    description: str = "",
    engine: str = "",
    explicit: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Return a normalized weight/type/storage dictionary for one target."""
    exp = explicit or {}
    cat = VERIFIED_TARGETS.get(target)
    if cat is None:
        for pref, entry in VERIFIED_PREFIXES:
            if target.startswith(pref):
                cat = entry
                break
    cat = cat or {}

    parsed_w, parsed_d, parsed_p = _parse_sizes_from_text(description, model_name)

    w_type = (
        str(exp.get("weight_type") or "").strip()
        or str(cat.get("type") or "").strip()
        or infer_weight_type(target, model_name, description, engine)
    )
    w_gib = _coerce_float(exp.get("weight_size_gib"))
    if w_gib is None:
        w_gib = _coerce_float(exp.get("weight_gib"))
    if w_gib is None and cat.get("weight_gib") is not None:
        w_gib = round(float(cat["weight_gib"]), 2)
    if w_gib is None:
        w_gib = round(parsed_w, 2) if parsed_w is not None else None

    d_gib = _coerce_float(exp.get("disk_storage_gib"))
    if d_gib is None:
        d_gib = _coerce_float(exp.get("disk_gib"))
    if d_gib is None and cat.get("disk_gib") is not None:
        d_gib = round(float(cat["disk_gib"]), 2)
    if d_gib is None:
        d_gib = round(parsed_d, 2) if parsed_d is not None else w_gib

    params = (
        str(exp.get("params") or "").strip()
        or str(cat.get("params") or "").strip()
        or parsed_p
        or None
    )
    note = (
        str(exp.get("storage_note") or "").strip()
        or str(cat.get("note") or "").strip()
        or None
    )

    kind = classify_weight_kind(w_type)
    type_short = shorten_weight_type(w_type)

    return {
        "type": w_type,
        "type_short": type_short,
        "kind": kind,
        "weight_gib": w_gib,
        "disk_gib": d_gib,
        "params": params,
        "note": note,
    }


def summarize_model_weights(members: list[dict[str, Any]]) -> dict[str, Any]:
    """Aggregate weight sizes, quant types, and disk storage spans across a model family's targets."""
    types_seen: set[str] = set()
    types_list: list[dict[str, str]] = []
    w_vals: list[float] = []
    d_vals: list[float] = []
    params: str | None = None

    for t in members:
        w = t.get("weights") or {}
        if not params and w.get("params"):
            params = str(w["params"])
        ts = str(w.get("type_short") or "").strip()
        if ts and ts != "Unknown" and ts not in types_seen:
            types_seen.add(ts)
            types_list.append({
                "label": str(w.get("type") or ts),
                "short": ts,
                "kind": str(w.get("kind") or "other"),
            })
        if isinstance(w.get("weight_gib"), (int, float)):
            w_vals.append(float(w["weight_gib"]))
        if isinstance(w.get("disk_gib"), (int, float)):
            d_vals.append(float(w["disk_gib"]))

    w_min = round(min(w_vals), 2) if w_vals else None
    w_max = round(max(w_vals), 2) if w_vals else None
    d_min = round(min(d_vals), 2) if d_vals else None
    d_max = round(max(d_vals), 2) if d_vals else None

    return {
        "params": params,
        "types": types_list,
        "weight_min_gib": w_min,
        "weight_max_gib": w_max,
        "disk_min_gib": d_min,
        "disk_max_gib": d_max,
        "weight_range": format_gib_range(w_min, w_max),
        "disk_range": format_gib_range(d_min, d_max),
    }


def measure_checkpoint_dir(path: Path) -> dict[str, Any]:
    """Measure exact on-disk storage and weight bytes for a local checkpoint directory."""
    root = Path(path).expanduser()
    if not root.is_dir():
        raise FileNotFoundError(f"checkpoint directory not found: {root}")
    total_b = 0
    weight_b = 0
    engram_b = 0
    ple_b = 0
    files = 0
    for dp, _, fns in os.walk(root):
        if "/.git" in dp or "/.cache" in dp:
            continue
        for fn in fns:
            if fn.startswith("."):
                continue
            fp = Path(dp) / fn
            try:
                sz = fp.stat().st_size
            except OSError:
                continue
            files += 1
            total_b += sz
            low = fn.lower()
            if low.endswith((".safetensors", ".bin", ".gguf", ".npz", ".pt", ".pth")):
                weight_b += sz
            if "engram" in low or "engram" in dp.lower():
                engram_b += sz
            if "ple" in low or "per_layer" in low:
                ple_b += sz
    return {
        "files": files,
        "disk_storage_gib": round(total_b / 1024**3, 2),
        "weight_size_gib": round(weight_b / 1024**3, 2),
        "engram_gib": round(engram_b / 1024**3, 2),
        "ple_gib": round(ple_b / 1024**3, 2),
    }
