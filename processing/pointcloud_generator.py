import numpy as np


def generate_pointcloud(image, depth):

    h, w = depth.shape

    points = []
    colors = []

    for y in range(0, h, 4):
        for x in range(0, w, 4):

            z = depth[y, x]

            X = (x - w/2) / w
            Y = -(y - h/2) / h
            Z = z

            points.append([X, Y, Z])

            r, g, b = image[y, x] / 255.0
            colors.append([r, g, b])

    return np.array(points), np.array(colors)