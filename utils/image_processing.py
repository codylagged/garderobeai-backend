import numpy as np
import cv2
from PIL import Image
import io

def read_image(image_bytes):
    image = Image.open(io.BytesIO(image_bytes))
    image = np.array(image)
    image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
    return image