def expand_string(s):
    result = []

    for char in s:
        first_index = s.find(char)
        repeat_count = first_index + 1
        result.append(char*repeat_count)
    return "-".join(result)

print(expand_string("abcaba"))