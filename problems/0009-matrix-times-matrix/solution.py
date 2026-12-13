def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    import numpy

    if len(a[0]) != len(b):
        return -1

    return numpy.array(a) @ numpy.array(b)