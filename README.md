# Rotation overlap of half-measure sets on the circle

**圆周上的旋转重叠** · [中文证明与图解](pdf/Circle-overlap.pdf) · [权重表](checks/circle_weights.txt)

把周长为 1 的圆涂黑一半，副本可以旋转四分之一圈到半圈。怎样涂，才能让这段范围内的最大重合长度尽量小？一般情形的上下界还差 **1/432**。若几乎每个内接正方形恰有两个黑色顶点，则最小值为 **3/16**。

For normalized length $\mu$ on $\mathbb R/\mathbb Z$, set

$$
C=\inf_{\mu(A)=1/2}\sup_{1/4\le t\le 1/2}\mu(A\cap(A+t)).
$$

The note gives **$5/27\le C\le 3/16$**. The unrestricted optimum is unresolved here. The problem and the upper construction are from [TheoremDB P2544](https://theoremdb.org/statements/P2544/).

1. **Construction.** Color cells 0, 1, 2, 3, 4, 5, 7 and 10 of a 16-cell circle. The overlaps at shifts of 4 through 8 cells are 3, 3, 3, 3 and 2 cells. Linear interpolation handles intermediate rotations.
2. **Lower bound.** [Page 2](pdf/Circle-overlap.pdf#page=2) gives a short bound of $(\sqrt{3}-1)/4$. [Page 3](pdf/Circle-overlap.pdf#page=3) uses an integer inequality for pairs of 16-bit words and an averaging argument to reach $5/27$. The [C++ checker](checks/check_circle_pairs.cpp) reads 800 weight rows and checks 135,528,448 ordered pairs after symmetry reduction.
3. **Balanced case.** [Pages 4–5](pdf/Circle-overlap.pdf#page=4) give the exact value and characterize equality when almost every inscribed square has two vertices in the set. [The Python check](checks/check_balanced.py) covers 64,800 representative pairs and the residual word constraints.

The finite checks certify the discrete inequalities. Passing from words to measurable sets uses the arguments in the note.

## Reproduce the finite checks

Use Python 3.10+ with assertions enabled and a C++17 compiler. The Python programs use only the standard library. From the repository root, run the following in a POSIX shell.

```sh
cd checks
python check_circle.py
python check_balanced.py
g++ -O3 -std=c++17 check_circle_pairs.cpp -o check_circle_pairs
./check_circle_pairs
```

[Recorded output](CHECKS.md) · [Automated checks](.github/workflows/checks.yml)

## Typesetting

Compile the [XeLaTeX source](source) twice from that directory using the matching PDF basename. The layout uses Palatino Linotype, Segoe UI and Consolas. Chinese text also uses SimSun, Microsoft YaHei and KaiTi.

## Related work by ZLsq

- [Centered maximal halos of finite unions of intervals](https://github.com/Z-L-sq/centered-maximal-interval-halos)
- [Sum-free subsets of Euclidean balls](https://github.com/Z-L-sq/sum-free-euclidean-balls)
- [Symmetric subsets and the folding problem](https://github.com/Z-L-sq/symmetric-subsets-folding-lean)
