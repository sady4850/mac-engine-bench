# M1 Pro, 16-core GPU, 32 GB

Qwen4-35B-A3B. macOS 27.2.1, on AC power, Low Power Mode off, 8 and 9 December 2026
(Magnitude 0.3.36: 17 December; llama.cpp b13435 and Strata 0.2.34: 18 December; Splash 1.9.1-m1 and Strata 0.2.38: 22 December, Strata 0.2.41: 23 December). Splash 1.9.3-m1, uzu 0.7.19, Magnitude 0.3.49 and 0.3.59 were measured on 30 December. oMLX 0.8.10rc1, Strata 0.2.48, llama.cpp b13842 and b13893, and uzu 0.7.20 were measured on 1 January 2027. Magnitude 0.3.60 was measured at 19 GiB on 1 January and at 23 GiB on 2 January 2027 (local time).
`python3 summarize.py results/m1-pro-16c-32gb` prints the medians below from the JSON files in
[`runs/`](runs), one folder per engine version.

## Results

[llama.cpp b13893 results for DFlash2 N3, N6 and no draft](#llamacpp-b13893-on-m1-pro)

[llama.cpp b13842 results for DFlash2 N2–N7, MTP and no draft](#llamacpp-b13842-on-m1-pro)

[Strata 0.2.48 results for MTP, DFlash2 and no draft](#strata-0248-on-m1-pro)

![Decode and prefill speed of each engine on this Mac](chart.svg)

Prefill in prompt tokens per second, decode in generated tokens per second, medians of 3 requests.
Temperature 0, thinking off, 256 tokens out.

| Engine | Weights | Draft | Prefill ~770 | Prefill ~5,880 | Decode code | Decode prose |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| [uzu (mirai CLI 0.7.20)](runs/uzu-0.7.20/) | Mirai-M (4-bit) | own speculator | 446 | 453 | **142.9** | **74.9** |
| Splash (splash-m1 1.9.3-m1) | UD-IQ4_XS GGUF | DFlash2 (Inco) | **581** | **602** | 116.6 | 58.2 |
| uzu (mirai CLI 0.7.19) | Mirai-M (4-bit) | own speculator | 314 | 339 | 76.2 | 34.7 |
| [oMLX 0.8.10rc1](runs/omlx-0.8.10rc1), FP16 activations | `mlx-community` MLX 4-bit (text) | DFlash2, block 4 | 400 | 490 | 75.6 | 51.2 |
| oMLX 0.8.6rc1, FP16 activations | `mlx-community` MLX 4-bit (text) | DFlash2, block 4 | 366 | 413 | 67.0 | 45.6 |
| oMLX 0.8.6rc1 | `mlx-community` MLX 4-bit (text) | DFlash2, block 4 | 300 | 326 | 60.1 | 38.7 |
| llama.cpp b13435 | UD-IQ4_XS GGUF | DFlash2, 7 tokens | 338 | 295 | 49.8 | 24.6 |
| llama.cpp b13435 | UD-IQ4_XS GGUF | DFlash2, 3 tokens | 338 | 306 | 48.4 | 32.4 |
| llama.cpp b13435 | UD-IQ4_XS GGUF | MTP, 3 tokens | 322 | 294 | 46.0 | 29.8 |
| uzu (mirai CLI 0.7.11) | Mirai-S (trellis) | own speculator | 270 | 294 | 45.5 | 19.0 |
| Strata 0.2.34 | UD-IQ4_XS GGUF (own pack) | MTP, 3 tokens | 326 | 332 | 37.4 | 28.7 |
| Strata 0.2.41, `QSA_SCORE_T=0` | UD-IQ4_XS GGUF (own pack) | MTP | 316 | 324 | 36.3 | 28.0 |
| Kapitsa 0.2.45 | Nace MLX 4-bit | MTP, depth 2 | 295 | 307 | 35.2 | 28.9 |
| llama.cpp b13435 | UD-IQ4_XS GGUF | none | 354 | 321 | 30.3 | 30.4 |
| Strata 0.2.38, `QSA_SCORE_T=0` | UD-IQ4_XS GGUF (own pack) | MTP, 3 tokens | 290 | 314 | 29.9 | 23.0 |
| Strata 0.2.34 | UD-IQ4_XS GGUF (own pack) | no MTP (its suffix drafter stays on) | 339 | 355 | 29.6 | 29.1 |
| Strata 0.2.38, `QSA_SCORE_T=0` | UD-IQ4_XS GGUF (own pack) | DFlash2 | 319 | 346 | 29.3 | 23.7 |
| Strata 0.2.38, `QSA_SCORE_T=0` | UD-IQ4_XS GGUF (own pack) | none | 312 | 343 | 29.1 | 29.2 |
| [Magnitude 0.3.60, 23 GiB cap](runs/magnitude-0.3.60-23g/dflash2.json) | UD-IQ4_XS GGUF | DFlash2 | 360 | 416 | 28.4 | 18.4 |
| Magnitude 0.3.59, 19 GiB memory cap | UD-IQ4_XS GGUF | DFlash2 selected | 282 | 373 | 38.4 | 15.2 |
| Magnitude 0.3.59, 19 GiB memory cap | UD-IQ4_XS GGUF | MTP selected | 262 | 368 | 17.8 | 13.3 |
| Magnitude 0.3.59, 19 GiB memory cap | UD-IQ4_XS GGUF | none | 337 | 383 | 11.2 | 10.8 |
| Magnitude 0.3.36, 19 GiB memory cap | UD-IQ4_XS GGUF | DFlash2 (Magnitude's) | 275 | 413 | 28.1 | 16.1 |
| Magnitude 0.3.36, 19 GiB memory cap | UD-IQ4_XS GGUF | MTP | 274 | 398 | 22.2 | 17.1 |
| Magnitude 0.3.36, 19 GiB memory cap | UD-IQ4_XS GGUF | none | 260 | 404 | 17.3 | 17.6 |
| Magnitude 0.3.49, 19 GiB memory cap | UD-IQ4_XS GGUF | DFlash2 selected | 354 | 401 | 11.4 | 11.3 |
| Magnitude 0.3.49, 19 GiB memory cap | UD-IQ4_XS GGUF | MTP selected | 298 | 393 | 11.1 | 7.1 |
| Magnitude 0.3.49, 19 GiB memory cap | UD-IQ4_XS GGUF | none | 314 | 399 | 9.8 | 11.3 |
| mlx-lm | | | does not run yet: see below | | | |

Decode with a draft model is cycles per second times tokens per cycle. The first is the engine's cost
of one verify pass, the second is how well the draft guesses:

| Engine, draft | Tokens per cycle, code / prose | Cycles per second |
| --- | --- | ---: |
| Splash 1.9.1, Inco DFlash2 (16-row block) | 5.6-6.4 / 2.8-3.0 | 17-20 |
| uzu 0.7.20 Mirai-M, own speculator | 6.0–6.1 / 2.7–3.3 | ~23.5 |
| uzu 0.7.19 Mirai-M, own speculator | 5.4-5.8 / 2.3-2.6 | ~13.4 |
| uzu 0.7.11 Mirai-S, own speculator | 5.6-5.7 / 2.3-2.5 | ~8.0 |
| oMLX 0.8.10rc1, DFlash2, block 4, adaptive, FP16 | 3.41–3.51 / 1.92–2.29 | 21.86 on code |
| oMLX 0.8.6rc1, DFlash2, block 4, adaptive (default) | 3.3-3.4 / 1.9 | ~18-20 |
| oMLX, the same with FP16 activations | 3.2-3.6 / 2.1 | ~20-21 |
| oMLX, DFlash2, block 8, adaptive | 3.5-3.7 / 1.85 | ~15-21 |
| oMLX, DFlash2, block 8, all rows verified | 5.22 / 2.44 | ~10 |
| llama.cpp, DFlash2, 3 tokens | 3.71 / 2.42 | ~13.0 |
| llama.cpp, DFlash2, 7 tokens | 5.45 / 2.67 | ~9.1 |
| llama.cpp, MTP, 3 tokens | 3.71 / 2.39 | ~12.4 |
| Strata 0.2.34, MTP, 3 tokens | 2.81 / 2.12 | ~13.2-13.6 |
| Strata 0.2.38, MTP, 3 tokens | 2.78 / 2.15 | ~10.5-10.8 |
| Strata 0.2.38, DFlash2 | 3.4-3.6 / 2.1-2.2 | 8.0-8.8 on code, 10.4-11.3 on prose |
| Kapitsa, MTP depth 2 (KFlash) | 2.56 / 2.12 | ~13.7 |
| Magnitude 0.3.36, its DFlash2 | 4.3-5.3 / 1.8-2.2 while the draft was on | 5-6.5 on code |

![Decode as verify passes per second times tokens per pass, each setup on this Mac](passes.svg)

![The same UD-IQ4_XS file in llama.cpp and Splash](same_file.svg)

mlx-lm 0.32.2 has no Qwen4-35B-A3B yet: support is in an open pull request
([ml-explore/mlx-lm#2140](https://github.com/ml-explore/mlx-lm/pull/2140)), and it loads the 11 GB n-gram (PLE)
table into memory with the rest, 31.3 GB for the 4-bit text checkpoint against this Mac's 26.8 GB
Metal working set. The other engines here keep that table on the SSD. To be measured when it can run.

### A ~29K-token document

The same 256-token answers after a 29.3K-token Wikipedia text, 2 repetitions. Cold prefill is the first question
of each repetition (code, after a new document), the same two requests for every engine:

| Engine | Cold prefill | Decode code | Decode prose |
| --- | ---: | --- | --- |
| [Splash 1.9.3-m1](runs/splash-1.9.3/inco_128k_29k.json) | 581 | 97.8 / 92.6 | 49.2 / 49.4 |
| Splash 1.9.1-m1 | 518-519 | 102.0 / 91.7 | 48.5 / 50.8 |
| [uzu 0.7.20, Mirai-M](runs/uzu-0.7.20/mirai_m_29k.json) | 452 | 138.6 / 134.5 | 67.1 / 64.8 |
| uzu 0.7.19, Mirai-M | 346 | 72.1 / 70.3 | 33.0 / 34.7 |
| uzu 0.7.11, Mirai-M | 349-359 | 74.8 / 75.7 | 35.8 / 33.2 |
| uzu 0.7.11, Mirai-S | 301-309 | 43.0 / 40.6 | 20.8 / 19.6 |
| llama.cpp, DFlash2, 3 tokens | 281 | 43.7 / 43.4 | 26.9 / 31.2 |
| llama.cpp, no draft | 306 | 28.2 / 28.1 | 28.1 / 27.8 |
| [oMLX 0.8.10rc1, FP16](runs/omlx-0.8.10rc1/dflash_fp16_29k.json) | 474 | 68.1 / 73.7 | 47.2 / 47.4 |
| oMLX 0.8.6rc1, FP16 activations | 368-398 | 52.8 / 59.9 | 34.5 / 38.1 |
| oMLX 0.8.6rc1 | 309-311 | 41.3 / 52.3 | 34.4 / 34.8 |
| Kapitsa | 229-240 | 29.3 / 35.4 | 24.2 / 29.8 |
| [Magnitude 0.3.60, 23 GiB, DFlash2](runs/magnitude-0.3.60-23g/dflash2_29k.json) | 264–267 | 30.1 / 36.2 | 13.0 / 14.6 |
| Magnitude 0.3.59, DFlash2 selected | 249-252 | 28.3 / 25.2 | 13.3 / 14.5 |
| Magnitude 0.3.59, MTP selected | 240-246 | 9.6 / 11.2 | 11.6 / 8.7 |
| Magnitude 0.3.59, no draft | 247-252 | 11.8 / 12.2 | 9.6 / 10.8 |
| Magnitude 0.3.36, DFlash2 | 282 | 21.8 / 21.5 | 14.5 / 14.0 |
| Magnitude 0.3.49, DFlash2 selected | 251-255 | 9.6 / 12.4 | 8.9 / 10.7 |
| Magnitude 0.3.49, MTP selected | 248-252 | 8.5 / 26.6 | 11.2 / 11.5 |
| Magnitude 0.3.49, no draft | 253 | 11.0 / 11.6 | 11.3 / 12.4 |
| Magnitude 0.3.36, no draft | 274-275 | 13.1 / 15.5 | 17.7 / 18.6 |
| Strata 0.2.34, MTP | 308-331 | 36.7 / 35.8 | 26.5 / 26.0 |
| Strata 0.2.38, MTP | 290-315 | 29.4 / 29.8 | 21.6 / 22.2 |
| Strata 0.2.38, DFlash2 | 310-331 | 28.0 / 29.4 | 22.4 / 22.0 |

Each repetition asks for code, then for prose with the same document in front. llama.cpp reused the
document for the second question (first token in ~1 s), and so did oMLX 0.8.6rc1 (~3 s).
oMLX 0.8.10rc1 reused 28,672 tokens both times (1.85 and 2.13 s to the first token).
uzu reuses a prefix only when the new prompt
extends the previous one, so its second question prefilled cold, and so did Kapitsa's (its SSD prefix
cache did not take it) and Magnitude 0.3.36's (~105 s to the first token both times).
Magnitude 0.3.49 and 0.3.59 each reused 24,576 tokens in all six follow-up requests.
Strata reused 16,384 tokens of the ~29K document in each follow-up request on 0.2.48.

With Chrome closed, Splash 1.9.3-m1 reused 24,576 tokens in both repetitions (8.1 s to the first token
both times). Splash 1.9.1-m1 reused the same number (9.1 and 9.6 s).

### Strata 0.2.48 on M1 Pro

DFlash2 gave the fastest code answers. With drafting off, Strata read prompts fastest and
generated prose at 30.0 tokens/s, 15% faster than DFlash2. The chart uses the best median
in each column across these three settings. Short medians pool six requests per task from
two server starts. The 29K medians use two repetitions on the second start, with cold
prefill measured on the code question.

| Mode | Prefill ~770 | Prefill ~5,880 | Code | Prose | Prefill 29K | Code 29K | Prose 29K | Data |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| DFlash2 | 361 | 426 | **33.7** | 26.0 | 414 | **32.2** | 25.6 | [1](runs/strata-0.2.48/dflash2.json) / [2](runs/strata-0.2.48/dflash2_run2.json) / [29K](runs/strata-0.2.48/dflash2_29k.json) |
| MTP | 345 | 418 | 33.0 | 25.5 | 416 | 30.6 | 23.5 | [1](runs/strata-0.2.48/mtp.json) / [2](runs/strata-0.2.48/mtp_run2.json) / [29K](runs/strata-0.2.48/mtp_29k.json) |
| No draft | **382** | **433** | 30.1 | **30.0** | **424** | 29.3 | **28.7** | [1](runs/strata-0.2.48/nodraft.json) / [2](runs/strata-0.2.48/nodraft_run2.json) / [29K](runs/strata-0.2.48/nodraft_29k.json) |

The [runner](../../bench/run_strata_0_2_48.py) uses Control and Qwen4 Metal 0.1.100,
the same UD-IQ4_XS weights and draft files as 0.2.38, and the default QSA settings.
Run `python3 bench/run_strata_0_2_48.py --run` for MTP and DFlash2. Add `--mode nodraft`
for the separate baseline. It sets `--drafting off --set suffix-draft=0 --set lookup-max-t=0`
because turning off MTP and DFlash2 alone still allows prompt lookup. All 28 baseline
requests reported `drafter=none` and zero proposed tokens.

### llama.cpp b13893 on M1 Pro

The official macOS arm64 build (02c61cb39) ran on Metal with the same weights, draft and flags as b13842.
The chart compares only the three configurations measured on this build. Each had three short requests
per task and two repetitions at 29K. N6 led on code and N3 led on prose at both context lengths.

| Mode | Prefill ~770 | Prefill ~5,880 | Code | Prose | Prefill 29K | Code 29K | Prose 29K | Data |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| DFlash2 N3 | 362 | 325 | 53.1 | 34.9 | 306 | 48.9 | 31.6 | [short](runs/llamacpp-b13893/dflash2_n3.json) / [29K](runs/llamacpp-b13893/dflash2_n3_29k.json) |
| DFlash2 N6 | 358 | 324 | 60.4 | 30.4 | 306 | 55.8 | 25.9 | [short](runs/llamacpp-b13893/dflash2_n6.json) / [29K](runs/llamacpp-b13893/dflash2_n6_29k.json) |
| No draft | 358 | 324 | 31.4 | 31.4 | 308 | 28.9 | 28.8 | [short](runs/llamacpp-b13893/nospec.json) / [29K](runs/llamacpp-b13893/nospec_29k.json) |

### llama.cpp b13842 on M1 Pro

Measured 1 January 2027 on AC power with Metal, commit 627e27c and the same UD-IQ4_XS weights
(@3260a77) as b13435. DFlash2 uses the RadixArk Q8_0 draft (@cb9d9b2). N is the maximum
number of draft tokens per step. See the [benchmark script](../../bench/run_llamacpp_b13842.py).

Rates in tokens/s are medians of three short requests or two long requests per task.
29K prefill uses the cold code requests. Bold marks the best b13842 values at the displayed precision.
Each row links to both sets of measurements.

| Mode | Prefill ~770 | Prefill ~5,880 | Code | Prose | Prefill 29K | Code 29K | Prose 29K | Data |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| DFlash2 N2 | 354 | 319 | 43.3 | **34.9** | 302 | 40.3 | 31.4 | [short](runs/llamacpp-b13842/dflash2_n2.json) / [29K](runs/llamacpp-b13842/dflash2_n2_29k.json) |
| DFlash2 N3 | 354 | **324** | 52.6 | 34.5 | 306 | 47.8 | **32.4** | [short](runs/llamacpp-b13842/dflash2_n3.json) / [29K](runs/llamacpp-b13842/dflash2_n3_29k.json) |
| DFlash2 N4 | 354 | 322 | 56.8 | 33.4 | 304 | 52.9 | 29.0 | [short](runs/llamacpp-b13842/dflash2_n4.json) / [29K](runs/llamacpp-b13842/dflash2_n4_29k.json) |
| DFlash2 N5 | 357 | 318 | 57.7 | 31.7 | 304 | 55.3 | 25.5 | [short](runs/llamacpp-b13842/dflash2_n5.json) / [29K](runs/llamacpp-b13842/dflash2_n5_29k.json) |
| DFlash2 N6 | 356 | 318 | **59.1** | 29.7 | 301 | 54.2 | 25.6 | [short](runs/llamacpp-b13842/dflash2_n6.json) / [29K](runs/llamacpp-b13842/dflash2_n6_29k.json) |
| DFlash2 N7 | **359** | **324** | 56.0 | 27.6 | 306 | **60.5** | 22.6 | [short](runs/llamacpp-b13842/dflash2_n7.json) / [29K](runs/llamacpp-b13842/dflash2_n7_29k.json) |
| MTP N3 | 344 | 309 | 49.3 | 31.9 | 291 | 44.5 | 28.2 | [short](runs/llamacpp-b13842/mtp3.json) / [29K](runs/llamacpp-b13842/mtp3_29k.json) |
| No draft | 358 | **324** | 30.9 | 30.9 | **308** | 28.7 | 28.4 | [short](runs/llamacpp-b13842/nospec.json) / [29K](runs/llamacpp-b13842/nospec_29k.json) |

N6 led on short code and N2 on short prose. After the 29K document, N7 led on code and N3 on prose.

### What stands out

- Splash 1.9.3 leads prefill at 602 tok/s on the 5,880-token prompt. [uzu 0.7.20](runs/uzu-0.7.20/)
  leads decode at 142.9 tok/s on code and 74.9 on prose, pooling six answers per task from two starts.
  Mirai-M @6c0c749 retains the main weights of @ea7122e but changes the speculator, so the comparison
  with 0.7.19 measures both updates. On the 29K document, uzu reused zero tokens on both follow-ups.
- llama.cpp's DFlash2 is much better from b13435 on. Before
  [ggml-org/llama.cpp#33695](https://github.com/ggml-org/llama.cpp/pull/33695) (16 December) llama.cpp gave
  Qwen4's DFlash2 drafts the mean of the hyper-connection streams instead of the attention input they were
  trained on, so the drafts loaded but guessed poorly: on code 2.81 tokens per cycle with 3 draft tokens in
  1.1.1 against 3.71 now, and 3.76 against 5.45 with 7. Code decode went from 37.2 to 48.4 tok/s (+30%) and
  prose from 27.3 to 32.4, so a draft now pays on prose too (30.4 without one). 7 draft tokens give 49.8 on
  code but 24.6 on prose; the charts keep 3. The draft has to be converted again with b13435 or later (see
  Setups): an older GGUF has no `dflash.target_feature_tap` key and runs as before. The 1.1.1 files are in
  [`runs/llamacpp-1.1.1/`](runs/llamacpp-1.1.1).
- [uzu 0.7.19 with Mirai-M](runs/uzu-0.7.19) reached 76.2 tok/s on code and 34.7 on prose,
  down 5.3% and 7.5% from [0.7.11](runs/uzu-0.7.11) (80.5 and 37.5). Prefill went from 338 to 314
  on ~770 tokens and from 340 to 339 on ~5,880. Both the engine and the model revision changed.
  The 0.7.19 short results pool six requests per metric across two server starts with Chrome and
  Telegram closed. The two code medians were 76.2 and 76.3 tok/s. Prose varied more (35.6 and 32.3)
  as the second run needed more verification passes per answer. The 0.7.11 baseline used one start.
- Kapitsa and Strata 0.2.34 with MTP land at 35-37 tok/s: an MTP head drafts 2-3 tokens, here 2.6-2.8 tokens
  per cycle at ~13-14 cycles per second. Kapitsa's KFlash tree has only the MTP head's candidates to work
  with here: it takes no block drafter for Qwen4. llama.cpp's MTP reaches 46.0 on code with 3.71 tokens per
  cycle (2.81 in 1.1.1): b13435 changed its Qwen4 MTP path
  ([#33702](https://github.com/ggml-org/llama.cpp/pull/33702),
  [#33778](https://github.com/ggml-org/llama.cpp/pull/33778)), and the newer upload of the file it ran has a
  new MTP head; these runs cannot tell the two apart.
- Strata 0.2.34 against 0.1.77 (8 December): prefill +26% on a ~770-token prompt and +7% on ~5,880 (326 / 332
  against 259 / 310), decode +5% on code and prose (37.4 / 28.7 against 35.5 / 27.2). The cycle rate is the same
  (~13.2-13.6 per second); the decode gain is in tokens per cycle (2.81 against 2.7 on code), likely from the new MTP
  sidecar 0.2.34 pins (made from Qwen's newer draft layer). The two server starts agree within 3%. On this Mac Strata's setup
  installs the model without MTP (its Mac guide: a Mac under 96 GB skips the MTP layer); `--drafting mtp` turns
  it on and the server picks `--spec 3`. Without MTP its suffix drafter still guesses from the prompt (28-32 of ~50
  drafted tokens accepted on code), so that row is 29.6, not a pure single-token figure. 0.2.34 does not offer DFlash2 for
  Qwen4 on a Mac ("DFlash2 is for Qwen3.8-Flash-Next only"), and `STRATA_METAL_F16=1` (fp16 decode windows) changed
  nothing measurable here (37.6 / 28.8, [`mtp_f16.json`](runs/strata-0.2.34/mtp_f16.json)). The 0.1.77 files are in
  [`runs/strata-0.1.77/`](runs/strata-0.1.77).
- Strata 0.2.38 (Qwen4 engine 0.1.89) decodes slower with a draft on this Mac than 0.2.34 (engine 0.1.84): MTP 29.9 on
  code and 23.0 on prose against 37.4 and 28.7. The draft guesses as well as before (2.78 tokens per cycle on code
  against 2.81), but there are fewer cycles per second (10.7 against 13.3). The same evening Strata 0.2.38 with engine
  0.1.84 switched back in gave 36.9 / 28.4, so it is the engine. Decode without a draft did not change. DFlash2 now
  runs for Qwen4 on this Mac and guesses more on code (3.4-3.6 tokens per cycle), but its cycles are slower still, so
  it ends level with no draft on code and below it on prose. `STRATA_METAL_F16=1` changed little (30.3 / 23.5).
- Strata 0.2.38 with its defaults gives wrong answers on longer prompts here: asked how many lines a list has, it was right
  on 2 or 3 of 7 lengths, and never past ~2,500 prompt tokens in the first of the two tries. It is a known bug
  ([Strata#10821](https://github.com/Niko1221/Strata/issues/10821)); with `STRATA_METAL_QSA_SCORE_T=0` all 7 were right, so the
  table's 0.2.38 rows use it. It is not what slows decode: one MTP start without it gave 28.4 / 22.0 (a browser was open when
  it began).
- With Chrome closed, oMLX 0.8.10rc1 reached 75.6 tok/s on code and 51.2 on prose. Each short
  median pools six requests across [two](runs/omlx-0.8.10rc1/dflash_fp16.json)
  [server starts](runs/omlx-0.8.10rc1/dflash_fp16_run2.json). Compared with 0.8.6rc1 at FP16,
  prefill rose 19% at 5,880 tokens and 24% at 29K. The two cold 29K requests took 63.25 and
  61.12 seconds to return the first token. The six short code answers took 75, 74, 73, 74, 74
  and 75 verification cycles, according to the server logs.
- On oMLX 0.8.6rc1, the default block of 4
  verifies at most 3 draft tokens, about 3.3 tokens per cycle on code against Splash's ~6. A block of 8
  does not help on this Mac: its adaptive controller still verifies 3-4 rows, and verifying all 8 halves
  the cycles per second (code 52.4, prose 24.9).
- On 0.8.6rc1, FP16 activations (oMLX's opt-in `activation_fp16_enabled`) add 22-27% to prefill and 11-18% to decode.
  M1 and M2 have no native bfloat16 arithmetic, so a bf16 forward is emulated. The table keeps both rows
  because the option is off by default; nothing here checks whether FP16 changes answer quality.
- At `--max-context 131072`, Splash 1.9.3-m1 gained 9.3% and 10.2% on prefill and 5.9% and 2.5% on
  code and prose decode over 1.9.1-m1. Each median pools six requests across two server starts.
  The [1.9.3 runs](runs/splash-1.9.3) used UD-IQ4_XS @e1bd236 and Inco @c57d1bb.
  A separate run with `--max-context 715936` (`inco_715936.json`) reached 101.1 and 52.6 tok/s
  on code and prose. One run cannot establish the effect of the context limit.
- Splash 1.9.1-m1 against 1.8.0-m1 (9 December), same weights, draft and flags: prefill +16% on ~770 tokens and +19% on
  ~5,880, decode +17% on code and +14% on prose. At 29K cold prefill is up 25% (519 against 416) and decode 17% on
  code and 24% on prose. Tokens per cycle did not change (6.17 on code, 2.93 on prose), so the decode gain is in
  cycles per second. The 1.9.1-m1 row is the median of 6 requests from two server starts, the 29K row is from one.
- Splash's `--kv-format nvfp4`, the 4-bit KV cache Qwen4 was trained with, costs little speed on this Mac: 518 / 535 on
  prefill, 108.8 on code and 54.7 on prose, 1-4% below the default int8, and about the spread between server starts. By
  Splash's own memory plan it keeps 450,545 tokens of context in memory against 262,129 with int8 (at
  `--max-memory 24G`). All int8 runs came first, then all NVFP4 runs, and a browser was open when the NVFP4 session
  began. The table keeps the default; the files are `inco_nvfp4*.json` in [`runs/splash-1.9.1/`](runs/splash-1.9.1).
- The update before that did not move Splash much here. 1.8.0-m1 brought faster Qwen4 decode and Inco's DFlash2
  draft (fine-tuned from RadixArk's on long contexts) as the default. On this Mac the engine change alone is
  within run-to-run noise, and the new draft adds about 3% on code and 4% on prose from tokens per cycle
  (prose in both runs, code only in the pooled median). The 1.8.0-m1 rows are medians of 6 requests from two
  server starts each, run in the order Inco, RadixArk, RadixArk, Inco:

  | Splash | Draft | Prefill ~770 / ~5,880 | Decode code | Decode prose |
  | --- | --- | --- | ---: | ---: |
  | 1.7.7-m1 | RadixArk @cb9d9b2 (its default) | 478 / 463 | 93.7 | 48.8 |
  | 1.8.0-m1 | RadixArk @cb9d9b2 | 444 / 457 | 91.5 | 47.9 |
  | 1.8.0-m1 | Inco @c5a9152 (its default) | 460 / 460 | 94.2 | 49.7 |
  | 1.9.1-m1 | Inco @c5a9152 (its default) | 532 / 546 | 110.1 | 56.8 |
  | 1.9.3-m1 | Inco @c57d1bb | 581 / 602 | 116.6 | 58.2 |

- Magnitude 0.3.60 uses the [23 GiB run](runs/magnitude-0.3.60-23g/) in the charts. The
  [server log](runs/magnitude-0.3.60-23g/dflash2.txt) confirms DFlash2 ran on all six short answers
  and all four 29K answers in one server start. Both follow-up requests reused 24,576 tokens.
  At [19 GiB](runs/magnitude-0.3.60/), the engine released the drafter before the short code answers
  in both measured starts. Their pooled medians were 11.8 tok/s on code and 17.6 on prose.
  The 19 GiB runs remain separate for comparison. Earlier releases used 19 GiB in the charts.
- Magnitude 0.3.59, Chrome closed, 19 GiB cap. The [DFlash2](runs/magnitude-0.3.59/dflash2.txt)
  and [MTP](runs/magnitude-0.3.59/mtp.txt) logs show neural drafting on all six short answers and all four
  long answers per setting. No drafter was released under memory pressure in these runs. DFlash2 reached
  38.4 tok/s on short code answers against 11.2 without a draft. MTP reached 17.8 on short code answers
  but trailed plain decoding on both 29K code requests (9.6 and 11.2 vs 11.8 and 12.2).
- In the [23 GiB MTP retest](runs/magnitude-0.3.59-23g/mtp.json) on 0.3.59, the [log](runs/magnitude-0.3.59-23g/mtp.txt)
  shows 799 accepted draft tokens across six short answers, up from 3 on 0.3.49. MTP ran on all six
  answers without a release. Code and prose reached 15.9 and 12.4 tok/s. This run did not reproduce
  [Magnitude #1013](https://github.com/magnitudedev/magnitude/issues/1013).
- Magnitude 0.3.49 ran with Chrome closed, a 19 GiB RAM cap and a fresh model load for each setting.
  The [server log excerpts](runs/magnitude-0.3.49/draft-summary.txt) show that memory pressure caused
  the engine to release both neural drafters. Neither ran during the six measured short answers in its
  respective run. With DFlash2 selected, the engine still tried prompt lookup. DFlash2 also stayed inactive on all four 29K answers. On the 29K code requests
  MTP ran in zero of 255 rounds in the first repetition and 37 of 40 in the second (8.5 vs 26.6 tok/s).
  The draft labels describe the requested settings. These measurements do not establish the speed
  of continuous speculative decoding.
- A separate [23 GiB MTP run](runs/magnitude-0.3.49-23g/mtp.json) with Chrome closed reached 267 and 403 tok/s
  on the two prefill sizes and 13.3 and 11.8 tok/s on code and prose. The [log](runs/magnitude-0.3.49-23g/mtp.txt)
  shows two releases with `bank hold ceiling`. Only the second code answer used MTP (10 of 252 rounds,
  3 tokens accepted). The tables use 19 GiB for 0.3.49.
- Magnitude 0.3.36 prefills a ~5,880-token prompt faster than llama.cpp on the same file (413 against 321), but its
  decode is slow on this Mac: 17 tok/s without a draft against llama.cpp's 30, and 28 on code with its DFlash2.
  Its draft guesses well on code (4.3-5.3 tokens per cycle); the verify passes are slow, 5-6.5 per second. Its
  own estimate for this setup was ~43 tok/s. Slow decode of this model on M1 Max and M1 Ultra is reported in
  [magnitude#532](https://github.com/magnitudedev/magnitude/issues/532).
  The two server starts with DFlash2 differ (31.2 and 22.7 on code, 19.4 and 13.0 on prose): in the second, its
  controller turned the draft off during the prose requests.
- Magnitude 0.3.36 needed a memory cap here. In short trials with its automatic limits, decode without a draft was
  9-12 tok/s, and with DFlash2 a request hung for over 7 minutes, with the log reporting a memory shortage; a
  22 GB cap failed the first DFlash2 request. 17 to 20.5 GB all worked and were about equally fast with DFlash2;
  The table uses 19 GiB for 0.3.36. The cap leaves part of the experts on the SSD: 44-65% were in memory after the runs.
- On uzu 0.7.11, Mirai-S decodes at about half Mirai-M's speed with the same acceptance: on M1 a trellis-coded
  weight costs more to decode than a 4-bit one, so each verify cycle takes ~1.8x longer.
- Battery: the 0.7.11 Mirai-M and llama.cpp 1.1.1 runs were repeated on AC after a first set on battery
  ([uzu](runs/uzu-0.7.11-battery), [llama.cpp](runs/llamacpp-1.1.1-battery)). The short runs were within
  2-3% on decode. After the 29K document llama.cpp's prose
  decode was about 6% slower on battery (23.2-23.5 against 24.5-25.2 on AC), its code 2-3%; Mirai-M was within
  run-to-run noise. Every table here is on AC.

## Setups

Every engine got the same treatment where it has the option: all routed experts resident in memory
(Magnitude decides that itself, see above),
temperature 0, thinking off, the same prompts.

| Engine | Files | Server |
| --- | --- | --- |
| Splash through 1.9.1 | `unsloth/Qwen4-35B-A3B-GGUF` UD-IQ4_XS @85a5118 (the main branch has a newer first part since 7 December), draft `incoai/Qwen4-35B-A3B-DFlash2` @c5a9152, the default since 1.8.0-m1 (1.7.7-m1 rows: `RadixArk/Qwen4-35B-A3B-Dflash2` @cb9d9b2) | `splash-m1 serve --model unsloth/Qwen4-35B-A3B-GGUF:UD-IQ4_XS --revision 85a51187d937d87d799be9a10fa30732ee31432c --language-only --max-memory 24G --max-context 131072`, plus `--draft-model <draft> --draft-revision <rev>` to pin a draft; request `reasoning_effort: none`; tokens per cycle as tokens / (tokens - accepted draft tokens) from `timings` |
| uzu | `trymirai/Qwen4-35B-A3B-M` @7822ea7a and `trymirai/Qwen4-35B-A3B-S` @91e7a5a, the revisions mirai 0.7.11 pins. Mirai 0.7.19 used `trymirai/Qwen4-35B-A3B-M` @ea7122e and 0.7.20 used @6c0c749 | `mirai server --model trymirai/Qwen4-35B-A3B-M --port 8090`; request `reasoning_effort: disabled`; tokens per cycle from `usage.spec_verify_ct` |
| llama.cpp | b13435 (commit 0c93da0) built from source with Metal; Homebrew's 1.2.0 predates the DFlash2 fix. The UD-IQ4_XS GGUF @3260a77, the newer upload (the 1.1.1 rows: @85a5118, see Caveats); the RadixArk draft @cb9d9b2 converted to GGUF Q8_0 with b13435's converter ([how](../../README.md#llamacpp-converting-a-dflash2-draft)) | `llama-server -m <UD-IQ4_XS-00001-of-00002.gguf> -ngl 99 -c 32768 -np 1 -fa on --jinja --no-mmproj`, plus `-md <draft.gguf> -ngld 99 --spec-type draft-dflash2 --spec-draft-n-max 3` or `--spec-type draft-mtp --spec-draft-n-max 3`; request `reasoning_effort: none` |
| Strata | Strata Terminal 0.2.34 (Control and engine 0.1.84, Metal) from the signed release; the UD-IQ4_XS GGUF @3260a77, placed in Strata's models folder (setup writes a 19.9 GB trunk view of it and its own pack); MTP sidecar `Qwen4-35B-A3B-MTP.strata` sha256 33251c4b..., the one 0.2.34 pins (0.1.77 rows: a88c15d2..., files in [`runs/strata-0.1.77/`](runs/strata-0.1.77)) | `strata launch --family qwen4-35b-a3b --model ud-iq4_xs --context 128k --vision off --parallel 1 --tune skip --drafting mtp` (the engine then runs `--mtp <rt> --spec 3`, all 10,240 experts in its arena) or `--drafting off`; request `reasoning_effort: off`; tokens per cycle as tokens / (tokens - accepted draft tokens) from `timings`. MTP rows: medians of 6 requests from two server starts |
| Strata 0.2.38 | Control 0.1.90 and Qwen4 engine 0.1.89 (Metal) from the signed feed; the same GGUF and MTP sidecar; draft `RadixArk/Qwen4-35B-A3B-Dflash2` @e2d5734. 0.2.38 rejects the draft pack it builds itself ([Strata#10718](https://github.com/Niko1221/Strata/issues/10718)), so the pack was made with 0.2.34's `dflash2_pack.py`, which gives the SHA-256 0.2.38 expects | as above with `--set STRATA_METAL_QSA_SCORE_T=0` and `--drafting mtp`, `dflash2` or `off`. Medians of 6 requests from two server starts with a draft, 3 from one start without. In [`runs/strata-0.2.38/`](runs/strata-0.2.38): `mtp_default.json` is without that setting, `mtp_engine0184.json` with engine 0.1.84 |
| Strata 0.2.41 | Control 0.1.93, Qwen4 engine, UD-IQ4_XS GGUF | Same MTP flags as 0.2.38, including `--set STRATA_METAL_QSA_SCORE_T=0`. Medians of 3 requests from [one server start](runs/strata-0.2.41/mtp.json). |
| Kapitsa | `nace-ai/Qwen4-35B-A3B-MLX-4bit` @cfe6918, its own MTP head (its GGUF import refuses the `qwen4exp` architecture, and it takes no block drafter for Qwen4) | `kapitsa serve --model nace-ai/Qwen4-35B-A3B-MLX-4bit@cfe6918... --context 128k --slots 1 --private`; request `reasoning_effort: none`; tokens per cycle from `usage.kapitsa.kflash.cycles` |
| [oMLX 0.8.10rc1](../../bench/run_omlx_0_8_10rc1.py) | Same target and draft revisions as 0.8.6rc1, MLX 0.33.0 with native kernels | `python3 bench/run_omlx_0_8_10rc1.py --run` uses FP16 activations, PLE on SSD, adaptive DFlash2 block 4 with draft quantization off, one concurrent request and memory guard off. The second start also runs 29K. |
| oMLX 0.8.6rc1 | `mlx-community/Qwen4-35B-A3B-4bit-text` @a273992 (31.3 GB, affine 4-bit, group 64), draft `RadixArk/Qwen4-35B-A3B-Dflash2` @cb9d9b2; installed from the v0.8.6rc1 tag with its native kernels built | `omlx serve --model-dir <dir> --max-concurrent-requests 1 --memory-guard off`, model settings `dflash_enabled: true`, `dflash_draft_model: <draft dir>`, `qwen4_ple_ssd_offload: true`, and `activation_fp16_enabled: true` for the FP16 row; request `reasoning_effort: none`; tokens per cycle from its `MTP[n] finish` log lines. The default memory guard refused the model (it leaves room for other apps: 15.4 GB against the 20.1 GB needed) |
| Magnitude | `unsloth/Qwen4-35B-A3B-GGUF` UD-IQ4_XS @3260a77, found in the Hugging Face cache; draft `magnitudedev/Qwen4-35B-A3B-GGUF` `Qwen4-35B-A3B-DFlash2-BF16.gguf` @8cc98e9 | `magnitude serve` (CLI, pinned to 0.3.36, 0.3.49, 0.3.59 or 0.3.60), `magnitude memory set --ram-max 23G` for 0.3.60 and `19G` for earlier chart entries, `magnitude models context <id> 32k`, `magnitude models drafter <id> <draft>`, `built-in` (MTP) or `none`; request `reasoning_effort: none` on `/inference/v1/chat/completions`; tokens per cycle as tokens / (tokens - accepted draft tokens) from `timings`. 0.3.36 used two starts with DFlash2 and without a draft, one with MTP. [0.3.49](runs/magnitude-0.3.49) and [0.3.59](runs/magnitude-0.3.59) used one load per setting, 3 requests per short metric. |

Process memory: uzu 0.7.11 18.6-19.7 GB with Mirai-M, 13.6 GB with Mirai-S (its n-gram table stays on the
SSD); llama.cpp 19.4-21.9 GB; Kapitsa 21.5 GB; oMLX 19.4 GB at load; Strata 0.2.34 24.4 GB after filling its arena (20.6 GB resident). Splash, Strata and oMLX keep their 11 GB n-gram (PLE) table on the SSD too.

## Caveats

- Different weights. Splash, llama.cpp, Strata and Magnitude run the same UD-IQ4_XS file; Kapitsa and oMLX run MLX
  4-bit builds (Nace's and `mlx-community`'s); uzu runs Mirai's own
  quantizations, which are closer to bf16 by Mirai's KL chart (Mirai-M ~4.3e-2 against UD-IQ4_XS ~5.3e-2),
  and Mirai-S keeps about 13 GB in memory against 19-22 GB for the others. Speed per byte is not the same comparison as speed per model.
- Different drafts: DFlash2 on Splash, llama.cpp and oMLX, Mirai's speculator on uzu, MTP on Kapitsa, MTP or DFlash2 on Strata.
  An MTP head drafts 2-3 tokens, a DFlash2 block up to 7-15: on code that caps MTP at about half DFlash2's tokens per cycle.
- Mirai-S is the revision mirai 0.7.11 pins; the repository has newer weights since.
- Magnitude, llama.cpp b13435, Strata 0.2.34 and 0.2.38 ran the newer upload of that file (@3260a77; Splash through 1.9.1, Strata 0.1.77
  and llama.cpp 1.1.1 @85a5118). Comparing a sample of every tensor, only the MTP head differs, so their DFlash2 and
  no-draft rows use the same model weights as the others; the llama.cpp and Magnitude MTP rows do not (Strata's MTP
  is its own sidecar, not the file's head).
- One Strata 0.2.34 start without MTP stopped answering for 593 s on a ~5,880-token prompt, and its watchdog
  restarted the engine; the run was discarded and a new start completed. The MTP runs had no such stall.
- The llama.cpp b13435 runs were taken with nothing else heavy open. A first attempt with a browser open pushed
  this 32 GB Mac into swap during the draft runs (a cold 29K prompt took 128-227 s instead of ~104 s, and
  decode dropped by up to 40%); it was discarded. The result files record macOS, power and the server command
  in `meta`.
- One run of each setup, unless noted. At temperature 0 Splash 1.7.7-m1 did not always repeat its text between
  server starts, so one prompt's tokens per cycle could move by about 5% (1.8.0-m1 fixes a race on
  M1/M2 that made Qwen4's output vary, paperniuk/splash#145; not re-checked here).
- Some engines' fastest paths need newer GPUs (uzu's persistent MoE kernel is for M3 and later).
  This is what an M1 owner gets today, not what each engine does at its best.
- This is speed only. Nothing here measures answer quality.
