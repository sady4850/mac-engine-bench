// written by build_site.py
const DATA = [
 {
  "id": "m1-pro-16c-32gb",
  "name": "M1 Pro, 16-core GPU, 32 GB",
  "model": "Qwen4-35B-A3B",
  "date": "Dated runs 18 Dec 2026 – 2 Jan 2027",
  "versions": "Splash 1.9.1-m1 and 1.9.3-m1 · uzu (mirai CLI) 0.7.11, 0.7.19 and 0.7.20 · oMLX 0.8.6rc1 and 0.8.10rc1 · llama.cpp b13435, b13842 and b13893 · Strata 0.2.34, 0.2.38, 0.2.41 and 0.2.48 · Kapitsa 0.2.45 · Magnitude 0.3.36, 0.3.49, 0.3.59 (19 GiB) and 0.3.60 (23 GiB)",
  "note": "macOS 27.2.1, on AC. Medians of 3 requests (Splash, oMLX 0.8.10rc1, uzu 0.7.19 and 0.7.20, Strata 0.2.34 and 0.2.38 with a draft, all Strata 0.2.48 modes, Magnitude 0.3.36 with DFlash2 and without a draft: 6, two starts), 256 tokens out, temperature 0, thinking off. Speed only. Both Magnitude drafters participated in all six short answers per setting on 0.3.59 and none on 0.3.49. Magnitude 0.3.60 used DFlash2 on all six answers at 23 GiB.",
  "long_note": "Magnitude 0.3.49 released its drafters under memory pressure. On 0.3.59 both drafters participated in all four 29K answers per setting. At 23 GiB, Magnitude 0.3.60 kept DFlash2 active on all four answers.",
  "rows": [
   {
    "engine": "Splash",
    "detail": "1.9.3, UD-IQ4_XS GGUF, Inco DFlash2 draft",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@e1bd2361e113c6445bcacb4f1f9c8b99e46a2dda",
    "draft_repo": "incoai/Qwen4-35B-A3B-DFlash2@c57d1bbcaafd9d1f76926faeec721d46328d4272",
    "short": {
     "code": 116.6,
     "prose": 58.2,
     "prefill1k": 581.0,
     "prefill8k": 602.0
    },
    "long": {
     "code": 95.2,
     "prose": 49.3,
     "prefill29k": 581.0
    }
   },
   {
    "engine": "Splash",
    "detail": "1.9.1, UD-IQ4_XS GGUF, Inco DFlash2 draft",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@85a51187d937d87d799be9a10fa30732ee31432c",
    "draft_repo": "incoai/Qwen4-35B-A3B-DFlash2@c5a9152602aa9af9165e518f1df3aa09688217fe",
    "short": {
     "code": 110.1,
     "prose": 56.8,
     "prefill1k": 532.0,
     "prefill8k": 546.0
    },
    "long": {
     "code": 96.8,
     "prose": 49.7,
     "prefill29k": 519.0
    }
   },
   {
    "engine": "uzu",
    "detail": "0.7.19, Mirai-M (4-bit), own speculator",
    "draft": "Own speculator",
    "weights_repo": "trymirai/Qwen4-35B-A3B-M@ea7122e605f2b16e5c08d3e3772516ed47b2fdb6",
    "draft_repo": null,
    "short": {
     "code": 76.2,
     "prose": 34.7,
     "prefill1k": 314.0,
     "prefill8k": 339.0
    },
    "long": {
     "code": 71.2,
     "prose": 33.8,
     "prefill29k": 346.0
    }
   },
   {
    "engine": "uzu",
    "detail": "0.7.11, Mirai-M (4-bit), own speculator",
    "draft": "Own speculator",
    "weights_repo": "trymirai/Qwen4-35B-A3B-M@7822ea7a2ffbde94054b8f5fc9bf4d158bf4c111",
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
     "prefill29k": 354.0
    }
   },
   {
    "engine": "oMLX",
    "detail": "0.8.10rc1, MLX 4-bit, DFlash2, FP16 activations",
    "draft": "DFlash2",
    "weights_repo": "mlx-community/Qwen4-35B-A3B-4bit-text@a273992c21ffb7ce7fdfd67c360a6497d5bb364f",
    "draft_repo": "RadixArk/Qwen4-35B-A3B-Dflash2@cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7",
    "short": {
     "code": 75.6,
     "prose": 51.2,
     "prefill1k": 400.0,
     "prefill8k": 490.0
    },
    "long": {
     "code": 70.9,
     "prose": 47.3,
     "prefill29k": 474.0
    }
   },
   {
    "engine": "oMLX",
    "detail": "0.8.6rc1, MLX 4-bit, DFlash2, FP16 activations",
    "draft": "DFlash2",
    "weights_repo": "mlx-community/Qwen4-35B-A3B-4bit-text@a273992c21ffb7ce7fdfd67c360a6497d5bb364f",
    "draft_repo": "RadixArk/Qwen4-35B-A3B-Dflash2@cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7",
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
    "detail": "0.8.6rc1, MLX 4-bit, DFlash2 draft",
    "draft": "DFlash2",
    "weights_repo": "mlx-community/Qwen4-35B-A3B-4bit-text@a273992c21ffb7ce7fdfd67c360a6497d5bb364f",
    "draft_repo": "RadixArk/Qwen4-35B-A3B-Dflash2@cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7",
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
    "detail": "0.7.11, Mirai-S (trellis), own speculator",
    "draft": "Own speculator",
    "weights_repo": "trymirai/Qwen4-35B-A3B-S@91e7a5a73748f7b27a43d0434474ae984dc45ab2",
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
     "prefill29k": 305.0
    }
   },
   {
    "engine": "llama.cpp",
    "detail": "b13435, UD-IQ4_XS GGUF, DFlash2 draft, 3 tokens",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": "RadixArk/Qwen4-35B-A3B-Dflash2@cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7",
    "short": {
     "code": 48.4,
     "prose": 32.4,
     "prefill1k": 338.0,
     "prefill8k": 306.0
    },
    "long": {
     "code": 43.6,
     "prose": 29.0,
     "prefill29k": 281.0
    }
   },
   {
    "engine": "Strata",
    "detail": "0.2.34, UD-IQ4_XS GGUF, MTP",
    "draft": "MTP",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": null,
    "short": {
     "code": 37.4,
     "prose": 28.7,
     "prefill1k": 326.0,
     "prefill8k": 332.0
    },
    "long": {
     "code": 36.2,
     "prose": 26.3,
     "prefill29k": 319.0
    }
   },
   {
    "engine": "Kapitsa",
    "detail": "Nace MLX 4-bit, MTP depth 2",
    "draft": "MTP",
    "weights_repo": "nace-ai/Qwen4-35B-A3B-MLX-4bit@cfe6918330af8f80d23b56821e02394efa4f71f4",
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
    "detail": "b13435, UD-IQ4_XS GGUF, no draft",
    "draft": "None",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": null,
    "short": {
     "code": 30.3,
     "prose": 30.4,
     "prefill1k": 354.0,
     "prefill8k": 321.0
    },
    "long": {
     "code": 28.2,
     "prose": 28.0,
     "prefill29k": 306.0
    }
   },
   {
    "engine": "Strata",
    "detail": "0.2.38, UD-IQ4_XS GGUF, MTP",
    "draft": "MTP",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": null,
    "short": {
     "code": 29.9,
     "prose": 23.0,
     "prefill1k": 290.0,
     "prefill8k": 314.0
    },
    "long": {
     "code": 29.6,
     "prose": 21.9,
     "prefill29k": 302.0
    }
   },
   {
    "engine": "Strata",
    "detail": "0.2.34, UD-IQ4_XS GGUF, no MTP",
    "draft": "None",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": null,
    "short": {
     "code": 29.6,
     "prose": 29.1,
     "prefill1k": 339.0,
     "prefill8k": 355.0
    },
    "long": null
   },
   {
    "engine": "Strata",
    "detail": "0.2.38, UD-IQ4_XS GGUF, DFlash2 draft",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": "RadixArk/Qwen4-35B-A3B-Dflash2@e2d573467f835d61d460885e34eb2b0fdd52f187",
    "short": {
     "code": 29.3,
     "prose": 23.7,
     "prefill1k": 319.0,
     "prefill8k": 346.0
    },
    "long": {
     "code": 28.7,
     "prose": 22.2,
     "prefill29k": 320.0
    }
   },
   {
    "engine": "Strata",
    "detail": "0.2.38, UD-IQ4_XS GGUF, no draft",
    "draft": "None",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": null,
    "short": {
     "code": 29.1,
     "prose": 29.2,
     "prefill1k": 312.0,
     "prefill8k": 343.0
    },
    "long": null
   },
   {
    "engine": "Magnitude",
    "detail": "0.3.36, UD-IQ4_XS GGUF, DFlash2 selected",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": "magnitudedev/Qwen4-35B-A3B-GGUF@8cc98e98b3d032819822cb24e6f1c3053e81af16",
    "short": {
     "code": 28.1,
     "prose": 16.1,
     "prefill1k": 275.0,
     "prefill8k": 413.0
    },
    "long": {
     "code": 21.7,
     "prose": 14.3,
     "prefill29k": 282.0
    }
   },
   {
    "engine": "Magnitude",
    "detail": "0.3.36, UD-IQ4_XS GGUF, MTP selected",
    "draft": "MTP",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": null,
    "short": {
     "code": 22.2,
     "prose": 17.1,
     "prefill1k": 274.0,
     "prefill8k": 398.0
    },
    "long": null
   },
   {
    "engine": "Magnitude",
    "detail": "0.3.36, UD-IQ4_XS GGUF, no draft",
    "draft": "None",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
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
     "prefill29k": 274.0
    }
   },
   {
    "engine": "Strata",
    "detail": "0.2.41, UD-IQ4_XS GGUF, MTP",
    "draft": "MTP",
    "weights_repo": null,
    "draft_repo": null,
    "short": {
     "code": 36.3,
     "prose": 28.0,
     "prefill1k": 316.0,
     "prefill8k": 324.0
    },
    "long": null
   },
   {
    "engine": "Magnitude",
    "detail": "0.3.49, UD-IQ4_XS GGUF, DFlash2 selected",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": "magnitudedev/Qwen4-35B-A3B-GGUF@8cc98e98b3d032819822cb24e6f1c3053e81af16",
    "short": {
     "code": 11.4,
     "prose": 11.3,
     "prefill1k": 354.0,
     "prefill8k": 401.0
    },
    "long": {
     "code": 11.0,
     "prose": 9.8,
     "prefill29k": 253.0
    }
   },
   {
    "engine": "Magnitude",
    "detail": "0.3.49, UD-IQ4_XS GGUF, MTP selected",
    "draft": "MTP",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": null,
    "short": {
     "code": 11.1,
     "prose": 7.1,
     "prefill1k": 298.0,
     "prefill8k": 393.0
    },
    "long": {
     "code": 17.6,
     "prose": 11.3,
     "prefill29k": 250.0
    }
   },
   {
    "engine": "Magnitude",
    "detail": "0.3.49, UD-IQ4_XS GGUF, no draft",
    "draft": "None",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": null,
    "short": {
     "code": 9.8,
     "prose": 11.3,
     "prefill1k": 314.0,
     "prefill8k": 399.0
    },
    "long": {
     "code": 11.3,
     "prose": 11.9,
     "prefill29k": 253.0
    }
   },
   {
    "engine": "Magnitude",
    "detail": "0.3.59, UD-IQ4_XS GGUF, DFlash2 selected",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": "magnitudedev/Qwen4-35B-A3B-GGUF@8cc98e98b3d032819822cb24e6f1c3053e81af16",
    "short": {
     "code": 38.4,
     "prose": 15.2,
     "prefill1k": 282.0,
     "prefill8k": 373.0
    },
    "long": {
     "code": 26.8,
     "prose": 13.9,
     "prefill29k": 250.0
    }
   },
   {
    "engine": "Magnitude",
    "detail": "0.3.59, UD-IQ4_XS GGUF, MTP selected",
    "draft": "MTP",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": null,
    "short": {
     "code": 17.8,
     "prose": 13.3,
     "prefill1k": 262.0,
     "prefill8k": 368.0
    },
    "long": {
     "code": 10.4,
     "prose": 10.1,
     "prefill29k": 243.0
    }
   },
   {
    "engine": "Magnitude",
    "detail": "0.3.59, UD-IQ4_XS GGUF, no draft",
    "draft": "None",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": null,
    "short": {
     "code": 11.2,
     "prose": 10.8,
     "prefill1k": 337.0,
     "prefill8k": 383.0
    },
    "long": {
     "code": 12.0,
     "prose": 10.2,
     "prefill29k": 249.0
    }
   },
   {
    "engine": "Magnitude",
    "detail": "0.3.60, UD-IQ4_XS GGUF, DFlash2, 23 GiB",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": "magnitudedev/Qwen4-35B-A3B-GGUF@8cc98e98b3d032819822cb24e6f1c3053e81af16",
    "short": {
     "code": 28.4,
     "prose": 18.4,
     "prefill1k": 360.0,
     "prefill8k": 416.0
    },
    "long": {
     "code": 33.1,
     "prose": 13.8,
     "prefill29k": 265.0
    }
   },
   {
    "engine": "llama.cpp",
    "detail": "b13842, UD-IQ4_XS GGUF, DFlash2 draft, 2 tokens",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": "RadixArk/Qwen4-35B-A3B-Dflash2@cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7",
    "short": {
     "code": 43.3,
     "prose": 34.9,
     "prefill1k": 354.0,
     "prefill8k": 319.0
    },
    "long": {
     "code": 40.3,
     "prose": 31.4,
     "prefill29k": 302.0
    }
   },
   {
    "engine": "llama.cpp",
    "detail": "b13842, UD-IQ4_XS GGUF, DFlash2 draft, 3 tokens",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": "RadixArk/Qwen4-35B-A3B-Dflash2@cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7",
    "short": {
     "code": 52.6,
     "prose": 34.5,
     "prefill1k": 354.0,
     "prefill8k": 324.0
    },
    "long": {
     "code": 47.8,
     "prose": 32.4,
     "prefill29k": 306.0
    }
   },
   {
    "engine": "llama.cpp",
    "detail": "b13842, UD-IQ4_XS GGUF, DFlash2 draft, 4 tokens",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": "RadixArk/Qwen4-35B-A3B-Dflash2@cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7",
    "short": {
     "code": 56.8,
     "prose": 33.4,
     "prefill1k": 354.0,
     "prefill8k": 322.0
    },
    "long": {
     "code": 52.9,
     "prose": 29.0,
     "prefill29k": 304.0
    }
   },
   {
    "engine": "llama.cpp",
    "detail": "b13842, UD-IQ4_XS GGUF, DFlash2 draft, 5 tokens",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": "RadixArk/Qwen4-35B-A3B-Dflash2@cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7",
    "short": {
     "code": 57.7,
     "prose": 31.7,
     "prefill1k": 357.0,
     "prefill8k": 318.0
    },
    "long": {
     "code": 55.3,
     "prose": 25.5,
     "prefill29k": 304.0
    }
   },
   {
    "engine": "llama.cpp",
    "detail": "b13842, UD-IQ4_XS GGUF, DFlash2 draft, 6 tokens",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": "RadixArk/Qwen4-35B-A3B-Dflash2@cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7",
    "short": {
     "code": 59.1,
     "prose": 29.7,
     "prefill1k": 356.0,
     "prefill8k": 318.0
    },
    "long": {
     "code": 54.2,
     "prose": 25.6,
     "prefill29k": 301.0
    }
   },
   {
    "engine": "llama.cpp",
    "detail": "b13842, UD-IQ4_XS GGUF, DFlash2 draft, 7 tokens",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": "RadixArk/Qwen4-35B-A3B-Dflash2@cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7",
    "short": {
     "code": 56.0,
     "prose": 27.6,
     "prefill1k": 359.0,
     "prefill8k": 324.0
    },
    "long": {
     "code": 60.5,
     "prose": 22.6,
     "prefill29k": 306.0
    }
   },
   {
    "engine": "llama.cpp",
    "detail": "b13842, UD-IQ4_XS GGUF, MTP, 3 tokens",
    "draft": "MTP",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": null,
    "short": {
     "code": 49.3,
     "prose": 31.9,
     "prefill1k": 344.0,
     "prefill8k": 309.0
    },
    "long": {
     "code": 44.5,
     "prose": 28.2,
     "prefill29k": 291.0
    }
   },
   {
    "engine": "llama.cpp",
    "detail": "b13842, UD-IQ4_XS GGUF, no draft",
    "draft": "None",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": null,
    "short": {
     "code": 30.9,
     "prose": 30.9,
     "prefill1k": 358.0,
     "prefill8k": 324.0
    },
    "long": {
     "code": 28.7,
     "prose": 28.4,
     "prefill29k": 308.0
    }
   },
   {
    "engine": "Strata",
    "detail": "0.2.48, UD-IQ4_XS GGUF, DFlash2 draft",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": "RadixArk/Qwen4-35B-A3B-Dflash2@e2d573467f835d61d460885e34eb2b0fdd52f187",
    "short": {
     "code": 33.7,
     "prose": 26.0,
     "prefill1k": 361.0,
     "prefill8k": 426.0
    },
    "long": {
     "code": 32.2,
     "prose": 25.6,
     "prefill29k": 414.0
    }
   },
   {
    "engine": "Strata",
    "detail": "0.2.48, UD-IQ4_XS GGUF, MTP",
    "draft": "MTP",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": null,
    "short": {
     "code": 33.0,
     "prose": 25.5,
     "prefill1k": 345.0,
     "prefill8k": 418.0
    },
    "long": {
     "code": 30.6,
     "prose": 23.5,
     "prefill29k": 416.0
    }
   },
   {
    "engine": "Strata",
    "detail": "0.2.48, UD-IQ4_XS GGUF, no draft",
    "draft": "None",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": null,
    "short": {
     "code": 30.1,
     "prose": 30.0,
     "prefill1k": 382.0,
     "prefill8k": 433.0
    },
    "long": {
     "code": 29.3,
     "prose": 28.7,
     "prefill29k": 424.0
    }
   },
   {
    "engine": "uzu",
    "detail": "0.7.20, Mirai-M (4-bit), own speculator",
    "draft": "Own speculator",
    "weights_repo": "trymirai/Qwen4-35B-A3B-M@6c0c749c534c35adf2568fc03747809193c04749",
    "draft_repo": null,
    "short": {
     "code": 142.9,
     "prose": 74.9,
     "prefill1k": 446.0,
     "prefill8k": 453.0
    },
    "long": {
     "code": 136.5,
     "prose": 65.9,
     "prefill29k": 452.0
    }
   },
   {
    "engine": "llama.cpp",
    "detail": "b13893, UD-IQ4_XS GGUF, DFlash2 draft, 3 tokens",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": "RadixArk/Qwen4-35B-A3B-Dflash2@cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7",
    "short": {
     "code": 53.1,
     "prose": 34.9,
     "prefill1k": 362.0,
     "prefill8k": 325.0
    },
    "long": {
     "code": 48.9,
     "prose": 31.6,
     "prefill29k": 306.0
    }
   },
   {
    "engine": "llama.cpp",
    "detail": "b13893, UD-IQ4_XS GGUF, DFlash2 draft, 6 tokens",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": "RadixArk/Qwen4-35B-A3B-Dflash2@cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7",
    "short": {
     "code": 60.4,
     "prose": 30.4,
     "prefill1k": 358.0,
     "prefill8k": 324.0
    },
    "long": {
     "code": 55.8,
     "prose": 25.9,
     "prefill29k": 306.0
    }
   },
   {
    "engine": "llama.cpp",
    "detail": "b13893, UD-IQ4_XS GGUF, no draft",
    "draft": "None",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": null,
    "short": {
     "code": 31.4,
     "prose": 31.4,
     "prefill1k": 358.0,
     "prefill8k": 324.0
    },
    "long": {
     "code": 28.9,
     "prose": 28.8,
     "prefill29k": 308.0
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
  "long_note": "Measured 17 Dec 2026. Cold prefill is the first question of each repetition. oMLX loaded the model inside its first request (26.4 s with FP16 activations, 16.8 s without); that time is left out.",
  "rows": [
   {
    "engine": "Splash",
    "detail": "UD-IQ4_XS GGUF, Inco DFlash2 draft",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": "incoai/Qwen4-35B-A3B-DFlash2@c5a9152602aa9af9165e518f1df3aa09688217fe",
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
    "weights_repo": "mlx-community/Qwen4-35B-A3B-oQ4e-mtp@b2ba2a33a33b9885ec2795ad418bcf54735499d1",
    "draft_repo": "incoai/Qwen4-35B-A3B-DFlash2@c5a9152602aa9af9165e518f1df3aa09688217fe",
    "short": {
     "code": 94.1,
     "prose": 61.7,
     "prefill1k": 574.0,
     "prefill8k": 688.0
    },
    "long": {
     "code": 77.3,
     "prose": 48.9,
     "prefill29k": 641.0
    }
   },
   {
    "engine": "oMLX",
    "detail": "oQ4e MLX, DFlash2 draft",
    "draft": "DFlash2",
    "weights_repo": "mlx-community/Qwen4-35B-A3B-oQ4e-mtp@b2ba2a33a33b9885ec2795ad418bcf54735499d1",
    "draft_repo": "incoai/Qwen4-35B-A3B-DFlash2@c5a9152602aa9af9165e518f1df3aa09688217fe",
    "short": {
     "code": 74.5,
     "prose": 52.9,
     "prefill1k": 438.0,
     "prefill8k": 511.0
    },
    "long": {
     "code": 68.8,
     "prose": 44.6,
     "prefill29k": 497.0
    }
   },
   {
    "engine": "llama.cpp",
    "detail": "UD-IQ4_XS GGUF, DFlash2 draft, 3 tokens",
    "draft": "DFlash2",
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
    "draft_repo": "incoai/Qwen4-35B-A3B-DFlash2@c5a9152602aa9af9165e518f1df3aa09688217fe",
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
    "weights_repo": "unsloth/Qwen4-35B-A3B-GGUF@3260a77d6f04ad2a5b227b1915b6a1d148140fad",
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
