import numpy as np
from scipy.spatial import Delaunay


def generate_mesh(points):

    pts2d = points[:, :2]

    tri = Delaunay(pts2d)

    faces = tri.simplices

    return points, faces