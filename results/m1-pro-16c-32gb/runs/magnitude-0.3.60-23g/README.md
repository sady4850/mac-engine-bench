# Magnitude 0.3.60 at 23 GiB on M1 Pro

One fresh server start with UD-IQ4_XS @3260a77, DFlash2 BF16 @8cc98e9 and 32K context. Only the host memory cap changed from the [19 GiB repeat](../magnitude-0.3.60/dflash2_run2.json). The service reported 24,696,061,952 bytes.

The [log](dflash2.txt) confirms neural drafting on all six [short answers](dflash2.json) (requests 11–16) and all four [29K answers](dflash2_29k.json) (requests 18–21). The server kept the same model instance and never released the drafter during the run. The 19 GiB repeat had zero neural rounds on all three short code answers.
