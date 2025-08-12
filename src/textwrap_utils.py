def wrap_text(text, width):
    """Greedy wrap for monospaced-ish small font."""
    words = text.split()
    lines, current = [], []
    length = 0
    for w in words:
        if length + (1 if current else 0) + len(w) <= width:
            current.append(w)
            length += (1 if current[:-1] else 0) + len(w)
        else:
            lines.append(" ".join(current))
            current = [w]
            length = len(w)
    if current:
        lines.append(" ".join(current))
    return lines
