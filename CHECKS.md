# Finite verification record

Local run with Python 3.10, Node.js 24 or GCC 13 as applicable. Commands are in the [README](README.md). These checks cover the programs and data indicated below.

## check_circle.py

```text
256 pairs of quartets checked. All 56 mixed pairs force a monochromatic triple.
16-cell construction. Intersection counts at shifts 4 through 8: [3, 3, 3, 3, 2]
Lower bound (sqrt(3)-1)/4 is between 0.1830127 and 0.1830128.
```

## check_balanced.py

```text
64800 representative pairs verified. Maximum balanced score: 0
Tight diagonal representatives: [255, 735, 1005, 1695, 1755]
All 64 residual words checked. The 32 blocks allow only stay or advance.
Four distance rows verified. Balanced minimum = 3/16.
2,046 discrete selectors checked against the symmetry characterization.
```

## check_circle_pairs.cpp

```text
Keys: 800. Representatives: 2068. Ordered pairs checked: 135528448.
Maximum integer score: -6794 at 3, 25677.
Passed. The averaging argument gives C >= 5/27.
```
