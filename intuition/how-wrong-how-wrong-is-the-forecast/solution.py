def wrongness(forecast, actual):
    import numpy as np

    f = np.array(forecast)
    a = np.array(actual)

    return np.mean((f - a) ** 2)
