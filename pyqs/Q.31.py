def find_harmonic_length_for_loop(s: str) -> int:
    """
    Finds the length of the harmonic pattern using a for loop.
    """
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    total_length = 0
    current_pos = 0

    # This loop will try segment lengths from 2 ('ab') up to 27.
    # We go up to 27 because the longest possible valid segment is 26 ('a' through 'z').
    for segment_len in range(2, 28):
        
        # Build the next harmonic segment (e.g., 'ab', then 'abc', etc.)
        segment = alphabet[0:segment_len]
        
        # Check if the rest of the string 's' starts with this segment
        if s.startswith(segment, current_pos):
            # If it matches, update our totals
            total_length += len(segment)
            current_pos += len(segment)
        else:
            # If it doesn't match, the pattern is broken.
            # We stop checking for any more segments.
            break
            
    return total_length

# --- Example from the problem ---
input_string = "ababcabc"
output = find_harmonic_length_for_loop(input_string)
print(f"Input: '{input_string}'")
print(f"Output: {output}")