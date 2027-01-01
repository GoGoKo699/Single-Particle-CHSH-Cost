"""Independently contract a two-qubit block and the reference number grid."""
from math import pi, sqrt
import numpy as np


def sine(r):
    a = np.sin(np.arange(1, r+2)*pi/(r+2))
    return a/np.linalg.norm(a)


def limits(x, y):
    # Optimize each block separately via the correlation matrix singular values.
    # The two arrays hold amplitudes including the zero boundary.
    zz, xx = -(x*x+y*y)/2, x*y
    full = (2*np.hypot(zz, xx)).sum()
    fixed = sqrt(2)*(xx-zz).sum()
    return 2*sqrt(2)-full, 2*sqrt(2)-fixed


def evaluate(N):
    a = sine(N)
    joint = limits(np.r_[0, a], np.r_[a, 0])
    b = sine(N//2)
    t = np.outer(np.r_[0, b], np.r_[b, 0])
    sep = limits(t, t.T)
    return joint, sep


# Finite-sector optimization beats optimizing just the average visibility.
lj, uj = evaluate(2)[0]
assert lj < uj-1e-3
assert abs(uj - sqrt(2)*(1-np.cos(pi/4))) < 1e-12
for size in (32, 128, 512, 1536):
    joint, sep = evaluate(size)
    assert 0 < joint[0] <= joint[1] and 0 < sep[0] <= sep[1]
    print(size, "scaled deficits", *(round(d*size**2, 5) for d in joint+sep))
assert abs(sep[1]/joint[1] - 8) < .06
assert abs(joint[0]*size**2 - pi**2/sqrt(2)) < .05
