def solve_fruit_frequency(s):
    counts = {}
    for char in s:
        counts[char] = counts.get(char, 0) + 1

    odd_counts = []
    even_counts = []
    for count in counts.values():
        if count%2 == 0:
            even_counts.append(count)
        else:
            odd_counts.append(count)
    max_odd = max(odd_counts)
    min_even = min(even_counts)

    return abs(max_odd - min_even)

print(solve_fruit_frequency("aartfu"))
