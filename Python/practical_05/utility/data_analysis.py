import random
import numpy as np


def _validate_data(data):
    if not data:
        raise ValueError("Dataset cannot be empty.")


def mean(data):
    """Return the mean of a list of numbers."""
    _validate_data(data)
    return float(np.mean(data))


def median(data):
    """Return the median of a list of numbers."""
    _validate_data(data)
    return float(np.median(data))


def mode(data):
    """Return the mode (or list of modes on tie) of a list of numbers."""
    _validate_data(data)
    values, counts = np.unique(data, return_counts=True)
    max_count = np.max(counts)
    modes = [float(val) for val, cnt in zip(values, counts) if cnt == max_count]
    return modes[0] if len(modes) == 1 else modes


def variance(data):
    """Return the variance of a list of numbers."""
    _validate_data(data)
    return float(np.var(data))


def standard_deviation(data):
    """Return the standard deviation of a list of numbers."""
    _validate_data(data)
    return float(np.std(data))


def generate_sample_data(size=10, low=1, high=100):
    """Generate a random sample dataset using the built-in random module."""
    if size <= 0:
        raise ValueError("Sample size must be positive.")
    return [random.randint(low, high) for _ in range(size)]
