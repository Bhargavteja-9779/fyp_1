"""Minimum detectable difference between two binomial proportions (two-sided alpha, given power),
using the standard formula with null and alternative variances (solved numerically)."""
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq

def mdc(p, n, alpha=0.05, power=0.8, phi=1.0):
    """Smallest increase d (proportion scale) detectable when both years have n isolates; phi inflates variances."""
    za, zb = norm.ppf(1 - alpha / 2), norm.ppf(power)
    p = min(p, 1 - p)  # detectability is symmetric about 0.5; compute the change away from the nearer boundary
    def f(d):
        p2 = min(p + d, 1 - 1e-9); pb = (p + p2) / 2
        return za * np.sqrt(phi * 2 * pb * (1 - pb) / n) + zb * np.sqrt(phi * (p * (1 - p) + p2 * (1 - p2)) / n) - d
    hi = 1 - p - 1e-9
    return float(brentq(f, 1e-9, hi)) if f(hi) < 0 else float("nan")
