import numpy as np
import pandas as pd

def zscore(x: pd.Series, window: int) -> pd.Series:
    """(x - rolling mean) / rolling std (ddof=1), using data up to and including t."""
    raise NotImplementedError  # TODO

def half_life(spread: pd.Series) -> float:
    """Fit diff(s)_t = a + b*s_{t-1}; return -ln2 / ln(1+b)."""
    raise NotImplementedError  # TODO

def pairs_position(z: pd.Series, entry: float = 2.0, exit: float = 0.5) -> pd.Series:
    """+1 after z < -entry, -1 after z > entry, 0 after |z| < exit, else keep the previous value."""
    raise NotImplementedError  # TODO

if __name__ == "__main__":
    def check(name, ok): print("PASS" if ok else "FAIL", name)
    x = pd.Series([1., 2, 3, 4, 10])
    check("zscore", np.isclose(zscore(x, 3).iloc[-1], (10 - x[2:].mean()) / x[2:].std()))
    s = pd.Series(8 * 0.5 ** np.arange(12))
    check("half_life", np.isclose(half_life(s), 1.0))
    z = pd.Series([0, -2.5, -1, -0.2, 2.5, 1, 0])
    check("pairs_position", list(pairs_position(z)) == [0, 1, 1, 0, -1, -1, 0])
