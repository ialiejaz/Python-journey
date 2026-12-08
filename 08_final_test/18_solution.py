LEFT_SCORES = {"w": 4, "p": 3, "b": 2, "s": 1}
RIGHT_SCORES = {"m": 4, "q": 3, "d": 2, "z": 1}
RIGHT_TO_LEFT = {"m": "w", "q": "p", "d": "b", "z": "s"}
LEFT_TO_RIGHT = {"w": "m", "p": "q", "b": "d", "s": "z"}


def alphabet_war(fight: str) -> str:
    chars = list(fight)
    n = len(chars)

    for i, ch in enumerate(chars):
        if ch == "t":
            if i > 0 and chars[i - 1] in RIGHT_TO_LEFT:
                chars[i - 1] = RIGHT_TO_LEFT[chars[i - 1]]
            if i + 1 < n and chars[i + 1] in RIGHT_TO_LEFT:
                chars[i + 1] = RIGHT_TO_LEFT[chars[i + 1]]
        elif ch == "j":
            if i > 0 and chars[i - 1] in LEFT_TO_RIGHT:
                chars[i - 1] = LEFT_TO_RIGHT[chars[i - 1]]
            if i + 1 < n and chars[i + 1] in LEFT_TO_RIGHT:
                chars[i + 1] = LEFT_TO_RIGHT[chars[i + 1]]

    left_total = sum(LEFT_SCORES.get(c, 0) for c in chars)
    right_total = sum(RIGHT_SCORES.get(c, 0) for c in chars)

    if left_total > right_total:
        return "Left side wins!"
    if right_total > left_total:
        return "Right side wins!"
    return "Let's fight again!"


# Examples
print(alphabet_war("z"))  # "Right side wins!"
print(alphabet_war("tz"))  # "Left side wins!"
print(alphabet_war("zdqmwpbs"))  # "Let's fight again!"
print(alphabet_war("jbdt"))  # "Let's fight again!"