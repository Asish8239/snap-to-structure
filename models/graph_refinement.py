import numpy as np

def refine_features(features):

    refined = features + np.random.normal(0,0.01, size=features.shape)

    return refined