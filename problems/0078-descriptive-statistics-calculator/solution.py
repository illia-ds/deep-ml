import numpy as np
from scipy import stats

def descriptive_statistics(data: list | np.ndarray) -> dict:
    return {
        'mean': np.mean(data),
        'median': np.median(data),
        'mode': stats.mode(data).mode,
        'variance': np.std(data) ** 2,
        'standard_deviation': np.std(data),
        '25th_percentile': np.percentile(data, 25),
        '50th_percentile': np.percentile(data, 50),
        '75th_percentile': np.percentile(data, 75),
        'interquartile_range': np.percentile(data, 75) - np.percentile(data, 25),
    }
