def letter_pair(s):
    words = s.split()

    counts = {}
    order = []

    for word in words:
        if not word:
            continue

        pair = word[0] + word[-1]

        counts[pair] = counts.get(pair,0) + 1

        if pair not in order:
            order.append(pair)

    if not counts:
        return ""
    max_freq = max(counts.values())

    result = ""
    for pair in order:
        if counts[pair] == max_freq:
            result += pair
    return result
print(letter_pair("she is good grid god and ground player plotter"))