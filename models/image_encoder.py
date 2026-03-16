import cv2
import numpy as np

def encode_image(image_path):

    img = cv2.imread(image_path)
    img = cv2.resize(img, (224,224))

    img = img / 255.0

    features = np.mean(img, axis=(0,1))

    return features