# Magnitude 0.3.60 on M1 Pro

UD-IQ4_XS @3260a77, context 32768, 19 GiB cap. The server used a separate home directory with the existing Hugging Face cache. DFlash2 @8cc98e9 was selected for the following runs. See [server events in UTC](dflash2.txt).

- [First start](dflash2_initial.json) is diagnostic only. Magnitude replaced the model instance during the third short prefill (98 s to first token). It then released the drafter under memory pressure. Only the third code answer and the three prose answers used neural drafting.
- [29K](dflash2_29k.json) followed on that same start. All four answers used neural drafting (requests 12–15).
- [Short retest](dflash2.json) used a fresh start after the [baseline](nospec.json). Replacement occurred during warm-up. The engine released the drafter at the 19 GiB limit. All three code answers used zero neural rounds (requests 10–12). The three prose answers used neural drafting (requests 13–15). The code median measures fallback behavior.
- [29K baseline](nospec_29k.json) followed the short baseline with drafting disabled.

### Repeat at 19 GiB

The [short run](dflash2_run2.json) and [29K run](dflash2_run2_29k.json) shared a fresh server start after 30 seconds without new assessment completions. The [log](dflash2_run2.txt) shows no model replacement. The engine released the drafter at the memory cap after 154 decode steps. All three short code answers had zero neural rounds (requests 11–13). Neural drafting returned for all three prose answers (14–16) and remained active for all four 29K answers (18–21). The fixed prompt order means the difference between short code and prose may depend on when the drafter recovered.
