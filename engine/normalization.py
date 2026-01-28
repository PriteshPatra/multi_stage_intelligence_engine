def clamp(value, minimum=0.0, maximum=1.0):
    if value < minimum:
        return minimum
    if value > maximum:
        return maximum
    return value


def normalize_score(value):
    if value is None:
        return 0.0
    return clamp(float(value))
