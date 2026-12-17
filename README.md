# mac-engine-bench

Local inference engines side by side on Apple silicon Macs, with one client-side harness: the same
prompts, the same timing, each engine's own OpenAI-compatible server. Engines publish their numbers
for their own setups and newest Macs; this puts them next to each other on the Macs people have.

## Macs

[Pick a Mac, engine and draft on the results page](https://sady4850.github.io/mac-engine-bench/).

![Qwen4-35B-A3B on M1 Pro 32 GB: decode and prefill speed by engine](results/m1-pro-16c-32gb/chart.svg)

| Mac | Model | Engines measured | Fastest: prefill ~5,880 / decode code / prose |
| --- | --- | --- | --- |
| [M1 Pro, 16-core GPU, 32 GB](results/m1-pro-16c-32gb) | Qwen4-35B-A3B | Splash, uzu, oMLX, llama.cpp, Strata, Kapitsa, Magnitude | Splash: 460 / 94.2 / 49.7 |
| [M1 Max, 24-core GPU, 64 GB](results/m1-max-24c-64gb) | Qwen4-35B-A3B | Splash, oMLX, llama.cpp | Splash: 695 / 125.8 / 61.2 (prose level with oMLX FP16, 61.7) |

Each Mac's page has the full tables, the files and server commands, and its caveats. Prefill in prompt
tokens per second, decode in generated tokens per second, temperature 0, thinking off, 256 tokens out.
Speed only: nothing here measures answer quality.

## Run it

```sh
python3 bench/bench_engine.py http://127.0.0.1:8000/v1/chat/completions MODEL LABEL out.json '{"reasoning_effort": "none"}'
python3 bench/long_ctx.py http://127.0.0.1:8000/v1/chat/completions MODEL LABEL out_29k.json '{"reasoning_effort": "none"}'
```

`bench_engine.py`: 4 warm-up requests, then 3 prefill requests of ~1K and ~8K target tokens (the
prompts come out at ~770 and ~5,880 tokens with this tokenizer; each starts with a random nonce, so
nothing is cached), 3 code answers and 3 prose answers of 256 tokens. Timing is the client's: prefill
is prompt tokens over time to the first streamed token, decode is tokens after the first over the
time between the first and the last.

`long_ctx.py` downloads its document, the WikiText-2 test text, from
[sady4850/quant-references](https://huggingface.co/datasets/sady4850/quant-references) on first use
and checks its sha256.

## Add your Mac

1. Plug in, close other heavy apps.
2. Start each engine's server, with the files and flags of an existing page where your Mac allows it,
   or with what you run day to day, and write down which.
3. Run both scripts against each server.
4. Put the JSON files in `results/<chip>-<gpu cores>c-<memory>gb/` (for example `m4-max-40c-128gb`) with a
   `README.md` like the existing ones: macOS, power, engine versions, files with revisions, server
   commands, and a table from `python3 summarize.py results/<folder>`. For charts, add a `chart.json`
   like the existing ones and run `python3 chart.py results/<folder>` (and `card.py`, `decode_chart.py`).
   `python3 build_site.py` adds the same `chart.json` rows to the results page in `docs/`. Open a pull request.

## Engine notes

### llama.cpp: converting a DFlash2 draft

llama.cpp 1.1.1 (commit 1579b0254) has `draft-dflash2`, but its converter fails on the Qwen4-35B-A3B draft (`RadixArk/Qwen4-35B-A3B-Dflash2`):
`DFlashModel.set_vocab` calls the Qwen4 class's `set_vocab`, which calls `super()` on a DFlash
instance (`TypeError: super(type, obj)`). It converts when the target directory names the draft's
own architecture, so the draft takes the plain Qwen3 vocabulary path:

```sh
# target: config.json and tokenizer-compat/* of Qwen/Qwen4-35B-A3B
mkdir target && cp tokenizer-compat/* target/
python3 -c "import json; c = json.load(open('config.json')); c['architectures'] = ['DFlash2DraftModel']; json.dump(c, open('target/config.json', 'w'))"
python3 convert_hf_to_gguf.py <RadixArk/Qwen4-35B-A3B-Dflash2 snapshot> --target-model-dir target \
  --outtype q8_0 --outfile dflash2-Qwen4-35B-A3B-Q8_0.gguf
```

The draft GGUF then says pre-tokenizer `qwen35` against the target's `qwen4`; it loads and drafts.

## License

MIT for the code. The 29K document is WikiText-2 (CC BY-SA), downloaded, not included.
