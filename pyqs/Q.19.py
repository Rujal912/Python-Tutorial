


def replace_consecutive_chars_one_loop(s: str) -> str:
    if not s:
        return ""

    result_chars = []
    # Start by tracking the first character's streak.
    streak_char = s[0]
    streak_length = 1

    # Loop from the second character to the end.
    for i in range(1, len(s)):
        current_char = s[i]

        # If the streak of the same character continues...
        if current_char == streak_char:
            streak_length += 1
        # If the streak is broken by a new character...
        else:
            # First, process the streak that just ended.
            if streak_length >= 2:
                # If the streak was long, it becomes a '#'.
                # Only add it if the result isn't already ending with a '#'.
                if not result_chars or result_chars[-1] != '#':
                    result_chars.append('#')
            else:
                # If the streak was just 1, add the character itself.
                result_chars.append(streak_char)
            
            # Then, reset to start a new streak with the current character.
            streak_char = current_char
            streak_length = 1

    # After the loop finishes, there's one last streak to process.
    # We repeat the same logic for the very last streak in the string.
    if streak_length >= 2:
        if not result_chars or result_chars[-1] != '#':
            result_chars.append('#')
    else:
        result_chars.append(streak_char)

    return "".join(result_chars)

print(replace_consecutive_chars_one_loop("aabbbccdeeea"))