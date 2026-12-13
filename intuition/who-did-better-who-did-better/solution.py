def standout(score, class_scores):
    import numpy as np 
    return (score - np.mean(class_scores)) / np.std(class_scores)
