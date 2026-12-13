def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    import math
    length = 0 
    for i in range(len(a)):
        length += (a[i] - b[i]) ** 2

    return math.sqrt(length)
