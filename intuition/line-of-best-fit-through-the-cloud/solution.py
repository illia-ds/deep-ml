def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best
    import numpy as np

    x = np.array(xs)
    y = np.array(ys)

    return np.sum(x * y) / np.sum(x ** 2)
