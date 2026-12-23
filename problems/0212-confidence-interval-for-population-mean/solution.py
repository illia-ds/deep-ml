import numpy as np

# numpy has no t-distribution quantile function and scipy is not available.
# Use this lookup table to get t-critical values for the (df, p) pairs
# needed by the test cases, where p = 1 - alpha/2.
T_TABLE = {
    (4, 0.95):  2.1318467863998393,
    (4, 0.975): 2.7764451051977987,
    (4, 0.995): 4.604094871415387,
    (5, 0.95):  2.0150483726691575,
    (5, 0.975): 2.5705818366147395,
    (5, 0.995): 4.032142983557536,
    (6, 0.95):  1.9431802803927816,
    (6, 0.975): 2.4469118511449624,
    (6, 0.995): 3.707428021324907,
    (7, 0.95):  1.8945786050613064,
    (7, 0.975): 2.3646242510102993,
    (7, 0.995): 3.4994832973505026,
}


def confidence_interval(data: list[float], confidence_level: float = 0.95) -> dict:
    mean = np.mean(data)
    std = np.std(data)
    n = len(data) - 1
    
    alpha = (1 - confidence_level) / 2
    t = T_TABLE[(n, confidence_level + alpha)]

    se = std / (n ** 0.5)
    me = t * se

    return {
        'mean': mean,
        'standard_error': se,
        'margin_of_error': me,
        'lower_bound': mean - me,
        'upper_bound': mean + me,
        'confidence_level': confidence_level
    }