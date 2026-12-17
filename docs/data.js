// written by build_site.py
const DATA = [
 {
  "id": "m1-pro-16c-32gb",
  "name": "M1 Pro, 16-core GPU, 32 GB",
  "model": "Qwen4-35B-A3B",
  "date": "Measured 8-17 Dec 2026",
  "versions": "Splash 1.8.0-m1 · uzu (mirai CLI) 0.7.11 · oMLX 0.8.6rc1 · llama.cpp 1.1.1 · Strata 0.1.77 · Kapitsa 0.2.45 · Magnitude 0.3.36 (19 GB cap)",
  "note": "macOS 27.2.1, on AC. Medians of 3 requests (Splash, Magnitude: 6, two starts), 256 tokens out, temperature 0, thinking off. Speed only.",
  "long_note": "",
  "rows": [
   {
    "engine": "Splash",
    "detail": "UD-IQ4_XS GGUF, Inco DFlash2 draft",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@85a5118",
    "draft_repo": "incoai/Qwen4-35B-A3B-DFlash2@c5a9152",
    "short": {
     "code": 94.2,
     "prose": 49.7,
     "prefill1k": 460.0,
     "prefill8k": 460.0
    },
    "long": {
     "code": 82.6,
     "prose": 40.1,
     "prefill29k": 416.0
    }
   },
   {
    "engine": "uzu",
    "detail": "Mirai-M (4-bit), own speculator",
    "draft": "Own speculator",
    "weights_repo": "trymirai/Qwen4-35B-A3B-M@7822ea7a",
    "draft_repo": null,
    "short": {
     "code": 80.5,
     "prose": 37.5,
     "prefill1k": 338.0,
     "prefill8k": 340.0
    },
    "long": {
     "code": 75.3,
     "prose": 34.5,
     "prefill29k": 357.0
    }
   },
   {
    "engine": "oMLX",
    "detail": "MLX 4-bit, DFlash2, FP16 activations",
    "draft": "DFlash2",
    "weights_repo": "mlx-community/Qwen4-35B-A3B-4bit-text@a273992",
    "draft_repo": "RadixArk/Qwen4-35B-A3B-Dflash2@cb9d9b2",
    "short": {
     "code": 67.0,
     "prose": 45.6,
     "prefill1k": 366.0,
     "prefill8k": 413.0
    },
    "long": {
     "code": 56.3,
     "prose": 36.3,
     "prefill29k": 383.0
    }
   },
   {
    "engine": "oMLX",
    "detail": "MLX 4-bit, DFlash2 draft",
    "draft": "DFlash2",
    "weights_repo": "mlx-community/Qwen4-35B-A3B-4bit-text@a273992",
    "draft_repo": "RadixArk/Qwen4-35B-A3B-Dflash2@cb9d9b2",
    "short": {
     "code": 60.1,
     "prose": 38.7,
     "prefill1k": 300.0,
     "prefill8k": 326.0
    },
    "long": {
     "code": 46.8,
     "prose": 34.6,
     "prefill29k": 310.0
    }
   },
   {
    "engine": "uzu",
    "detail": "Mirai-S (trellis), own speculator",
    "draft": "Own speculator",
    "weights_repo": "trymirai/Qwen4-35B-A3B-S@91e7a5a",
    "draft_repo": null,
    "short": {
     "code": 45.5,
     "prose": 19.0,
     "prefill1k": 270.0,
     "prefill8k": 294.0
    },
    "long": {
     "code": 41.8,
     "prose": 20.2,
     "prefill29k": 309.0
    }
   },
   {
    "engine": "llama.cpp",
    "detail": "UD-IQ4_XS GGUF, DFlash2 draft, 3 tokens",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@85a5118",
    "draft_repo": "RadixArk/Qwen4-35B-A3B-Dflash2@cb9d9b2",
    "short": {
     "code": 37.2,
     "prose": 27.3,
     "prefill1k": 334.0,
     "prefill8k": 276.0
    },
    "long": {
     "code": 34.7,
     "prose": 24.9,
     "prefill29k": 288.0
    }
   },
   {
    "engine": "Strata",
    "detail": "own IQ4_XS pack, MTP, 3 tokens",
    "draft": "MTP",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@85a5118",
    "draft_repo": null,
    "short": {
     "code": 35.5,
     "prose": 27.2,
     "prefill1k": 259.0,
     "prefill8k": 310.0
    },
    "long": null
   },
   {
    "engine": "Kapitsa",
    "detail": "Nace MLX 4-bit, MTP depth 2",
    "draft": "MTP",
    "weights_repo": "nace-ai/Qwen4-35B-A3B-MLX-4bit@cfe6918",
    "draft_repo": null,
    "short": {
     "code": 35.2,
     "prose": 28.9,
     "prefill1k": 295.0,
     "prefill8k": 307.0
    },
    "long": {
     "code": 32.4,
     "prose": 27.0,
     "prefill29k": 234.0
    }
   },
   {
    "engine": "llama.cpp",
    "detail": "UD-IQ4_XS GGUF, no draft",
    "draft": "None",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@85a5118",
    "draft_repo": null,
    "short": {
     "code": 30.8,
     "prose": 30.8,
     "prefill1k": 347.0,
     "prefill8k": 318.0
    },
    "long": null
   },
   {
    "engine": "Magnitude",
    "detail": "UD-IQ4_XS GGUF, own DFlash2 draft",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77",
    "draft_repo": "magnitudedev/Qwen4-35B-A3B-GGUF@8cc98e9",
    "short": {
     "code": 28.1,
     "prose": 16.1,
     "prefill1k": 275.0,
     "prefill8k": 413.0
    },
    "long": {
     "code": 21.7,
     "prose": 14.3,
     "prefill29k": 281.0
    }
   },
   {
    "engine": "Magnitude",
    "detail": "UD-IQ4_XS GGUF, no draft",
    "draft": "None",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77",
    "draft_repo": null,
    "short": {
     "code": 17.3,
     "prose": 17.6,
     "prefill1k": 260.0,
     "prefill8k": 404.0
    },
    "long": {
     "code": 14.3,
     "prose": 18.2,
     "prefill29k": 273.0
    }
   }
  ]
 },
 {
  "id": "m1-max-24c-64gb",
  "name": "M1 Max, 24-core GPU, 64 GB",
  "model": "Qwen4-35B-A3B",
  "date": "Measured 10 Dec 2026",
  "versions": "Splash 1.8.0-m1 · oMLX 0.8.6rc1 · llama.cpp b13083",
  "note": "macOS 26.7.3, on AC. Medians of 3 requests (Splash: 6, two server starts), 256 tokens out, temperature 0, thinking off. Speed only.",
  "long_note": "Measured 17 Dec 2026. oMLX's cold prefill differed a lot between its two requests: 392 and 677 with FP16 activations, 383 and 503 without.",
  "rows": [
   {
    "engine": "Splash",
    "detail": "UD-IQ4_XS GGUF, Inco DFlash2 draft",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77",
    "draft_repo": "incoai/Qwen4-35B-A3B-DFlash2@c5a9152",
    "short": {
     "code": 125.8,
     "prose": 61.2,
     "prefill1k": 710.0,
     "prefill8k": 695.0
    },
    "long": {
     "code": 108.0,
     "prose": 55.3,
     "prefill29k": 634.0
    }
   },
   {
    "engine": "oMLX",
    "detail": "oQ4e MLX, DFlash2, FP16 activations",
    "draft": "DFlash2",
    "weights_repo": "mlx-community/Qwen4-35B-A3B-oQ4e-mtp@b2ba2a3",
    "draft_repo": "incoai/Qwen4-35B-A3B-DFlash2@c5a9152",
    "short": {
     "code": 94.1,
     "prose": 61.7,
     "prefill1k": 574.0,
     "prefill8k": 688.0
    },
    "long": {
     "code": 77.3,
     "prose": 48.9,
     "prefill29k": 535.0
    }
   },
   {
    "engine": "oMLX",
    "detail": "oQ4e MLX, DFlash2 draft",
    "draft": "DFlash2",
    "weights_repo": "mlx-community/Qwen4-35B-A3B-oQ4e-mtp@b2ba2a3",
    "draft_repo": "incoai/Qwen4-35B-A3B-DFlash2@c5a9152",
    "short": {
     "code": 74.5,
     "prose": 52.9,
     "prefill1k": 438.0,
     "prefill8k": 511.0
    },
    "long": {
     "code": 68.8,
     "prose": 44.6,
     "prefill29k": 443.0
    }
   },
   {
    "engine": "llama.cpp",
    "detail": "UD-IQ4_XS GGUF, DFlash2 draft, 3 tokens",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77",
    "draft_repo": "incoai/Qwen4-35B-A3B-DFlash2@c5a9152",
    "short": {
     "code": 52.3,
     "prose": 38.3,
     "prefill1k": 490.0,
     "prefill8k": 460.0
    },
    "long": {
     "code": 45.8,
     "prose": 32.8,
     "prefill29k": 435.0
    }
   },
   {
    "engine": "llama.cpp",
    "detail": "UD-IQ4_XS GGUF, no draft",
    "draft": "None",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77",
    "draft_repo": null,
    "short": {
     "code": 41.2,
     "prose": 41.4,
     "prefill1k": 510.0,
     "prefill8k": 468.0
    },
    "long": {
     "code": 38.1,
     "prose": 37.7,
     "prefill29k": 460.0
    }
   }
  ]
 }
];
