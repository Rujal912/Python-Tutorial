def count_mappings(s):
    if not s:
        return 0
    
    single_digit_counting = len(s)

    two_digit_count = 0

    for i in range(len(s)-1):
        two_digit_num = int(s[i:i+2])


        if 10 <= two_digit_num <= 26:
            two_digit_count += 1

    return single_digit_counting + two_digit_count

print(count_mappings('226'))
print(count_mappings('11292'))