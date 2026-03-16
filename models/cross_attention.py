import numpy as np

def fuse_features(image_features, prior):

    fused = (image_features + prior) / 2

    return fused