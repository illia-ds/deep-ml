import numpy as np

def grouped_cv(values, groups):
    """Return {group: bias-corrected coefficient of variation or None}."""
    d = {}
    for v, g in zip(values, groups):
        if g not in d:
            d[g] = np.empty(0)
        d[g] = np.append(d[g], v)

    def cv(array) -> int:
        n = np.size(array)
        if n < 2:
            return None
            
        x = abs(np.mean(array))
        if x == 0:
            return None

        s = np.std(array, ddof=1)
        
        return (1 + 1 / (4 * n)) * (s / x)

    for g, a in d.items():
        d[g] = cv(a)
    
    return d

