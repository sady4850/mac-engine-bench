# mac-engine-bench

Local inference engines side by side on Apple silicon Macs, with one client-side harness: the same
prompts, the same timing, each engine's own OpenAI-compatible server. Engines publish their numbers
for their own setups and newest Macs; this puts them next to each other on the Macs people have.

## Macs

[Pick a Mac, engine and draft on the results page](https://sady4850.github.io/mac-engine-bench/).

![Qwen4-35B-A3B on M1 Pro 32 GB: decode and prefill speed by engine](results/m1-pro-16c-32gb/chart.svg)

Each column shows the best median for each engine’s latest measured version on this Mac.
The labels below the bars identify the winning settings, which can differ across columns.
We pool repeated runs of a setup before taking the median and rank settings before rounding.
See the [three llama.cpp b13893 setups](results/m1-pro-16c-32gb#llamacpp-b13893-on-m1-pro) or the [full b13842 sweep](results/m1-pro-16c-32gb#llamacpp-b13842-on-m1-pro) for all eight configurations.

| Mac | Model | Engines measured | Fastest: prefill ~5,880 / decode code / prose |
| --- | --- | --- | --- |
| [M1 Pro, 16-core GPU, 32 GB](results/m1-pro-16c-32gb) | Qwen4-35B-A3B | Splash, uzu, oMLX, llama.cpp, Strata, Kapitsa, Magnitude | 602 (Splash) / 142.9 (uzu) / 74.9 (uzu) |
| [M1 Max, 24-core GPU, 64 GB](results/m1-max-24c-64gb) | Qwen4-35B-A3B | Splash, oMLX, llama.cpp | 695 (Splash) / 125.8 (Splash) / 61.7 (oMLX FP16) |

Each Mac's page has the full tables, the files and server commands, and its caveats. Prefill in prompt
tokens per second, decode in generated tokens per second, temperature 0, thinking off, 256 tokens out.
Speed only: nothing here measures answer quality.

## Run it

```sh
export BENCH_ENGINE="engine and version" BENCH_SERVER_CMD="the server command, with files and revisions"
python3 bench/bench_engine.py http://127.0.0.1:8000/v1/chat/completions MODEL LABEL out.json '{"reasoning_effort": "none"}'
python3 bench/long_ctx.py http://127.0.0.1:8000/v1/chat/completions MODEL LABEL out_29k.json '{"reasoning_effort": "none"}'
```

`bench_engine.py`: 4 warm-up requests, then 3 prefill requests of ~1K and ~8K target tokens (the
prompts come out at ~770 and ~5,880 tokens with this tokenizer; each starts with a random nonce, so
nothing is cached), 3 code answers and 3 prose answers of 256 tokens. Timing is the client's: prefill
is prompt tokens over time to the first streamed token, so it includes the chat template, tokenizing and the
first decode step; decode is tokens after the first over the time between the first and the last streamed
chunk. If the engine reports loading the model inside a request (oMLX's `model_load_duration`), that time is
left out of prefill. Each result file also keeps the engine's own prefill figure where it reports one
(`server_prefill_tok_s`), the time and size of every streamed chunk (an engine that streams a block of
drafted tokens at once shows it there), the finish reason, the full answer, and a `meta` record: the Mac,
macOS, power, `BENCH_ENGINE`, `BENCH_SERVER_CMD` and the server's `/v1/models`. A request whose stream
carries an error or no token count stops the run; an answer shorter than 256 tokens prints a warning. The
file is written after every request.

`long_ctx.py` sends one short warm-up request, then twice: a new ~29K-token document with a code question,
and the same document with a prose question. Cold prefill on the pages is the first question of each
repetition; the second shows whether the engine reuses the document.

`long_ctx.py` downloads its document, the WikiText-2 test text, from
[sady4850/quant-references](https://huggingface.co/datasets/sady4850/quant-references) on first use
and checks its sha256.

Chart dates come from `meta.utc` in the runs behind the displayed values, including pooled starts.
The main SVG counts only the settings that win a column. The results page covers all published short runs.
Set `timezone` in the Mac’s `chart.json` to an IANA zone for local dates (default UTC).
“Dated runs” means some results lack timestamps. For older files with a documented date,
`legacy_dates` maps individual filenames to ISO dates.

## Add your Mac

1. Plug in, close other heavy apps.
2. Start each engine's server, with the files and flags of an existing page where your Mac allows it,
   or with what you run day to day, and write down which.
3. Run both scripts against each server.
4. Put the JSON files in `results/<chip>-<gpu cores>c-<memory>gb/runs/<engine>-<version>/<setup>.json` (for example
   `m4-max-40c-128gb/runs/llamacpp-b13435/dflash2_n3.json`). `_run2` marks a second server start and `_29k` the
   `long_ctx.py` run of the same setup; other conditions get their own folder (`uzu-0.7.11-battery`). A new engine
   version gets a new folder, and `chart.json` says which files are published. Next to `runs/`, add a
   `README.md` like the existing ones: macOS, power, engine versions, files with revisions, server commands,
   and a table from `python3 summarize.py results/<folder>`. For charts, add a `chart.json` like the
   existing ones and run `python3 chart.py results/<folder>` (and `card.py`, `decode_chart.py`).
   `python3 build_site.py` adds the same `chart.json` rows to the results page in `docs/`.
   After a push to main a GitHub Action runs these four scripts and commits what changed. Open a pull request.

## Engine notes

### llama.cpp: converting a DFlash2 draft

Use llama.cpp b13435 or later (Homebrew's 1.2.0 is older). Before
[#33695](https://github.com/ggml-org/llama.cpp/pull/33695) llama.cpp gave Qwen4-35B-A3B's DFlash2 drafts
the wrong hidden state, and its converter failed on them. Now the converter writes
`dflash.target_feature_tap = attn_input` into the draft, and llama.cpp reads it; a draft converted by an older
llama.cpp lacks the key and still runs the old way, so convert it again:

```sh
# target: config.json, tokenizer_config.json and tokenizer-compat/* of Qwen/Qwen4-35B-A3B
python3 convert_hf_to_gguf.py <RadixArk/Qwen4-35B-A3B-Dflash2 snapshot> --target-model-dir target \
  --outtype q8_0 --outfile dflash2-Qwen4-35B-A3B-Q8_0.gguf
```

Check the result: `dflash.target_feature_tap` is `attn_input` and `tokenizer.ggml.pre` is `qwen4`.

## License

MIT for the code. The 29K document is WikiText-2 (CC BY-SA), downloaded, not included.
