import numpy as np

def detect_color(img):
    avg_color = img.mean(axis=0).mean(axis=0)

    r, g, b = avg_color

    if r > 150 and g < 100:
        return "red"
    elif g > 150:
        return "green"
    elif b > 150:
        return "blue"
    else:
        return "neutral"