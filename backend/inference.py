import cv2
import numpy as np
import torch

from processing.pointcloud_generator import generate_pointcloud
from processing.mesh_generator import generate_mesh


def reconstruct(image_path):

    print("Loading image")

    img = cv2.imread(image_path)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    print("Running depth estimation")

    # Load MiDaS model
    model = torch.hub.load("intel-isl/MiDaS", "MiDaS_small")

    model.eval()

    # Load transforms
    midas_transforms = torch.hub.load("intel-isl/MiDaS", "transforms")

    transform = midas_transforms.small_transform

    # IMPORTANT FIX (NO unsqueeze)
    input_batch = transform(img)

    with torch.no_grad():

        prediction = model(input_batch)

        prediction = torch.nn.functional.interpolate(
            prediction.unsqueeze(1),
            size=img.shape[:2],
            mode="bicubic",
            align_corners=False,
        ).squeeze()

    depth = prediction.cpu().numpy()

    depth_norm = (depth - depth.min()) / (depth.max() - depth.min())

    depth_img = (depth_norm * 255).astype(np.uint8)

    depth_path = "output/depth.png"

    cv2.imwrite(depth_path, depth_img)

    print("Depth map saved")

    print("Generating 3D points")

    points, colors = generate_pointcloud(img, depth_norm)

    print("Generating mesh")

    vertices, faces = generate_mesh(points)

    return {
        "depth": "/" + depth_path,
        "points": points.tolist(),
        "colors": colors.tolist(),
        "vertices": vertices.tolist(),
        "faces": faces.tolist()
    }