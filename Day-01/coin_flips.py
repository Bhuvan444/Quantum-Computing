"""Compare the observed frequency of heads at different sample sizes."""
import numpy as np

rng = np.random.default_rng(42)
for shots in (10, 100, 1_000, 100_000):
    flips = rng.integers(0, 2, size=shots)
    heads = np.count_nonzero(flips == 0)
    print(f"{shots} flips: {heads} heads, {shots - heads} tails, P(heads) = {heads / shots:.3f}")
