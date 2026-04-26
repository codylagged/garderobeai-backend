def classify_clothing(img):
    h, w, _ = img.shape

    if h > w:
        return "dress"
    else:
        return "shirt"