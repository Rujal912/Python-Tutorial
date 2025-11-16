def freq_count(n,s):
    char_counts = {}
    for char in s:
        char_counts[char] = char_counts.get(char, 0) + 1
    
    freq_count = {}
    for count_value in char_counts.values():
        freq_count[count_value] = freq_count.get(count_value, 0)+1

    if len(set(freq_count.values())) == 1:
        return min(char_counts.values())
    else:
        max_freq_of_freq = 0
        for freq in freq_count.values():
            if freq > max_freq_of_freq:
                max_freq_of_freq = freq
        
        for orginal_freq, freq_of_freq in freq_count.items():
            if freq_of_freq == max_freq_of_freq:
                return orginal_freq

print(freq_count(9, "ACABABCCA"))
print(freq_count(20, "ACABDDABDCDACFAEGFDA"))
