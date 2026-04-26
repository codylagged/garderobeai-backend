def recommend_outfit(clothing_type, color, occasion, skin_tone):
    result = []

    if occasion == "formal":
        result.append("Wear with black trousers")
        result.append("Add blazer")

    elif occasion == "casual":
        result.append("Pair with jeans")

    elif occasion == "party":
        result.append("Add accessories")

    if skin_tone == "fair":
        if color in ["black", "blue"]:
            result.append("Good color choice")
        else:
            result.append("Try darker shades")

    elif skin_tone == "dark":
        if color in ["white", "yellow"]:
            result.append("Great contrast")
        else:
            result.append("Try bright colors")

    return result