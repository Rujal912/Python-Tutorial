def calculating_typing_distance(s):
    keyboard = "abcdefghijklmnopqrstuvwxyz"

    total = 0

    if len(s) <= 1:
        return 0
    
    for i in range(len(s)-1):
        current_char = s[i]
        next_char = s[i+1]

        pos_current = keyboard.find(current_char)
        pos_next = keyboard.find(next_char)

        distance = abs(pos_current - pos_next)
        total += distance
    return total

print(calculating_typing_distance("cba"))
print(calculating_typing_distance("qrty"))