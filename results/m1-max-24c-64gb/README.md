# M1 Max, 24-core GPU, 64 GB

Qwen4-35B-A3B. macOS 26.7.3, on AC power, 10 December 2026. Measured with `bench/bench_engine.py` of
mac-engine-bench, unchanged: temperature 0, thinking off (`reasoning_effort: none`), 256 tokens out,
medians of 3 requests, client-side timing.
`python3 summarize.py results/m1-max-24c-64gb` prints the medians below from the JSON files in
[`runs/`](runs), one folder per engine version.

## Results

![Decode and prefill speed of each engine on this Mac](chart.svg)

Prefill in prompt tokens per second, decode in generated tokens per second.

| Engine | Weights | Draft | Prefill ~770 | Prefill ~5,880 | Decode code | Decode prose |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Splash (splash-m1 1.8.0-m1), run 1 | UD-IQ4_XS GGUF | DFlash2 (Inco) | **714** | **696** | **126.6** | 59.9 |
| Splash (splash-m1 1.8.0-m1), run 2 | UD-IQ4_XS GGUF | DFlash2 (Inco) | 702 | 692 | 117.3 | **64.8** |
| oMLX 0.8.6rc1, FP16 activations | oQ4e MLX (oMLX's own 4-bit, BF16 tensors) | DFlash2 (Inco), block 4 | 574 | 688 | 94.1 | 61.7 |
| oMLX 0.8.6rc1 | oQ4e MLX (oMLX's own 4-bit, BF16 tensors) | DFlash2 (Inco), block 4 | 438 | 511 | 74.5 | 52.9 |
| llama.cpp b13083 | UD-IQ4_XS GGUF | DFlash2 (Inco, Q8_0 GGUF), 3 tokens | 490 | 460 | 52.3 | 38.3 |
| llama.cpp b13083 | UD-IQ4_XS GGUF | none | 510 | 468 | 41.2 | 41.4 |

Decode with a draft is cycles per second times tokens per cycle:

| Engine, draft | Tokens per cycle, code / prose | Cycles per second, code / prose |
| --- | --- | --- |
| Splash, Inco DFlash2 | 5.7-6.4 / 2.6-3.0 | ~20 / ~22 |
| oMLX, DFlash2 block 4, FP16 activations | 3.5-3.7 / 2.3-2.4 | ~26 / ~26 |
| oMLX, DFlash2 block 4 | 3.5-3.6 / 2.3 | ~21 / ~23 |
| llama.cpp, DFlash2, 3 tokens | 2.88 / 2.08 | ~18 / ~18 |

The two Splash runs pooled, as on the M1 Pro page (medians of 6 requests), give 710 / 695 prefill, 125.8 on
code and 61.2 on prose. Splash leads on prefill and code; on prose it is level with oMLX with FP16
activations (61.7).

Against the M1 Pro 16-core page, the same harness gives 1.5-1.7x the prefill (24 against 16 GPU cores) and
1.2-1.4x the decode. FP16 activations on oMLX add 31-35% to prefill and 17-26% to decode here, and bring
oMLX's prefill level with Splash's at ~5,880 tokens. The decode gain on code is approximate: without FP16,
oMLX was still speeding up over its three requests (64.6, 74.5, 80.8). Splash's code decode moved between
two server starts (126.6 and 117.3), and its text at temperature 0 also differed within one start.

### A ~29K-token document

Measured on 17 December 2026 with `bench/long_ctx.py`, unchanged, and the engine settings under
[Setups](#setups). Each repetition asks for code after a new 29K-token Wikipedia text, then for prose with the
same document in front. Two repetitions, both shown in order:

| Engine | Cold prefill | Decode code | Decode prose | Second question: first token, s | Cached tokens |
| --- | ---: | ---: | ---: | ---: | ---: |
| Splash | 633 / 636 | **110.3 / 105.7** | **56.5 / 54.0** | 7.7 / 7.7 | 24,576 |
| oMLX, FP16 activations | 605 / 677 | 73.8 / 80.9 | 48.4 / 49.5 | 1.5 / 1.4 | 28,672 |
| oMLX | 490 / 503 | 64.6 / 72.9 | 45.7 / 43.4 | 1.7 / 1.7 | 28,672 |
| llama.cpp, DFlash2, 3 tokens | 423 / 446 | 41.6 / 49.9 | 32.6 / 33.0 | 0.6 / 0.6 | 28,937-28,939 |
| llama.cpp, no draft | 460 / 461 | 38.2 / 38.0 | 37.5 / 37.9 | 0.6 / 0.6 | 28,937-28,938 |

Splash leads on decode. oMLX loads the model inside its first request, and these runs had no warm-up
before the document: the first repetition's time to the first token included 26.4 s of loading with FP16
activations and 16.8 s without (oMLX reports it as `model_load_duration`). The cold prefill column leaves that
out; with it, the first repetitions read 392 and 383. Without the load, oMLX with FP16 activations prefills the
document as fast as Splash or faster (605 / 677 against 633 / 636), and without FP16 at about 500. `long_ctx.py`
now sends a short warm-up request first. On the second question Splash is the slowest to the first token: it
reuses 24,576 tokens and prefills the last ~4.6K again, while llama.cpp and oMLX reuse nearly all of the document.

## Setups

| Engine | Files | Server |
| --- | --- | --- |
| Splash | `unsloth/Qwen4-35B-A3B-GGUF` UD-IQ4_XS @3260a77 (main, newer first part than @85a5118), draft `incoai/Qwen4-35B-A3B-DFlash2` @c5a9152 | `splash-m1 serve --model-dir <UD-IQ4_XS folder> --draft-model <draft> --offline --language-only --max-memory 24G --max-context 131072` |
| oMLX | `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` @b2ba2a3 (34.4 GB, BF16 non-quantized tensors, includes the MTP heads), draft `incoai/Qwen4-35B-A3B-DFlash2` @c5a9152 | `omlx serve --model-dir <dir> --max-concurrent-requests 1`, model settings `dflash_enabled: true`, `dflash_draft_model: <draft dir>`, `mtp_enabled: false`, `qwen4_ple_ssd_offload: true` (log: PLE mode mmap), `trust_remote_code: true` (the model's Python files are byte-identical to `Qwen/Qwen4-35B-A3B`'s), and `activation_fp16_enabled: true` for the FP16 row; memory guard at 48 GB |
| llama.cpp | the same UD-IQ4_XS GGUF; the Inco draft converted to GGUF Q8_0 (431 MB) | `llama-server -m <UD-IQ4_XS-00001-of-00002.gguf> -ngl 99 -c 32768 -np 1 -fa on --jinja --no-mmproj`, plus `-md <draft.gguf> -ngld 99 --spec-type draft-dflash2 --spec-draft-n-max 3` |

### Converting the Inco draft for llama.cpp

These runs used the workaround that llama.cpp needed before b13435, with the converter of b12999, and one more step: the
current `tokenizer-compat/tokenizer_config.json` of `Qwen/Qwen4-35B-A3B` names `TokenizersBackend`, a
tokenizer class that the converter's transformers does not have (`ValueError: Tokenizer class
TokenizersBackend does not exist`). Setting `tokenizer_class` to `Qwen2TokenizerFast` in the copy in the
target folder converts it; the vocabulary files are unchanged. From b13435 on, convert as in the
[main README](../../README.md#llamacpp-converting-a-dflash2-draft) instead.

## Caveats

- Different weights on oMLX: an oQ4e build instead of `mlx-community/Qwen4-35B-A3B-4bit-text`, and Inco's
  draft instead of RadixArk's. The oMLX rows compare engines on this Mac, not the same file as the M1 Pro page.
- llama.cpp b13083 predates [ggml-org/llama.cpp#33695](https://github.com/ggml-org/llama.cpp/pull/33695),
  which gives Qwen4's DFlash2 drafts the hidden state they were trained on. Its DFlash2 rows here understate
  llama.cpp: on the M1 Pro the fix (b13435, with the draft converted again) took code decode with 3 draft
  tokens from 37.2 to 48.4 tok/s and tokens per cycle from 2.81 to 3.71. Not re-measured on this Mac.
- llama.cpp b13083 with Inco's draft here, b13435 with RadixArk's on the M1 Pro page; UD-IQ4_XS at a newer
  revision of its first part.
- macOS 26.7.3 here, 27.2.1 on the M1 Pro page.
- One run per setup (two for Splash on the short prompts). Speed only: nothing here measures answer quality.
