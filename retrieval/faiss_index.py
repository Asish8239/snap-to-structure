import numpy as np
from models.shape_prior import get_shape_prior

def retrieve_shape_prior(features):

    prior = get_shape_prior(features)

    return prior