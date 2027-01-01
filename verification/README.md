# Reproduction

Use Python 3.11 or later from the repository root.

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

The script sums block scores and fixed-angle strategies on the number grid. It tests the strict finite-angle improvement and the leading hard-cap constants. The mean-energy argument is analytical.

## Example output

```text
32 scaled deficits 5.81077 6.17757 38.68617 43.66721
128 scaled deficits 6.65641 6.76545 50.77607 52.45885
512 scaled deficits 6.89613 6.92464 54.51364 54.96596
1536 scaled deficits 6.95112 6.96072 55.38778 55.54095
```

The final digits may vary with the numerical libraries. The script tests finite instances. The [proof](../science/number-cost.md) establishes the quantified result.
