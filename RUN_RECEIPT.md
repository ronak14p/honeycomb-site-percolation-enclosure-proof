# CPU verification receipt

Run `python3 -B record.py` from the repository root to regenerate this receipt.

Python 3.14.8 x86_64
Sun Dec 13 12:17:54 EST 2026

## `python3 -B verify_primary.py`

Exit 0 in 40635656 ns. Combined stdout and stderr follow.

```text
([('lower', '3735494873872499/3125000000000000000000', '96541/62500000000', '1871547481897339/15625000000000000'), ('upper', '1191094829801197/800000000000000000000', '3402341039/40000000000', '1382645964681287339893/91262165784000000000000000')], 4140)
rejected scale 0 999999
rejected lower 0 677796
rejected lower 1 820000
rejected lower 1 830000
rejected upper 0 717329
rejected upper 1 794000
rejected upper 1 796000
rejected site_charge 0 28268
rejected exit_charge 0 40970
rejected capacities 1 1
rejected offsets 2 [1, 0]
rejected wiring_count 0 4139
PASS primary
```

## `python3 -B verify_independent.py`

Exit 0 in 35092811 ns. Combined stdout and stderr follow.

```text
wirings 4140 double 450 series 216
rejected 677795 -> 677790
rejected 823284 -> 823000
rejected 823284 -> 823500
rejected 717330 -> 717300
rejected 795155 -> 795154
rejected 795155 -> 795200
rejected 28267 -> 28266
rejected 318062 -> 318061
rejected [1,2] -> [2,2]
rejected [0,1] -> [2,1]
rejected 4140 -> 4141
rejected 1000000 -> 999000
PASS independent
```

## SHA-256

```text
985b9fa1041f02e65195a9ba17fdd7a187f0aad9d6eb19a4e613c5084a55f46d paper/honeycomb-site-percolation-enclosure.tex
1c3316b6ba843b2045ae0e37eafc9f602b1d5d6cb62ceb14794a3d14870d65ae certificates/bounds.json
9a24a6d4cf6296b946784367d76cdc9e59f5980ffb338bc19a37800d05f4d7df verify_primary.py
cc85544b4dcdfdd2a7f07c74645d953ca63780c363ca5696a689f3c6319bdf23 verify_independent.py
ab0751961dd14abe07f67f7fcebe8b1339c70cf534be62f2e2a85018c2f028ac record.py
```
