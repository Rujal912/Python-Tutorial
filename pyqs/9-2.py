
def cost(s1,s2):
    s1_counts = {}

    for char in s1:
        if char in s1_counts:
            s1_counts[char] += 1
        else:
            s1_counts[char] = 1
            
    cost = 0
    
    # Step 2: Iterate through each character required by s2.
    for char in s2:
        # Check if the character is available in our dictionary with a count > 0.
        # .get(char, 0) safely handles cases where the char was not in s1.
        if s1_counts.get(char, 0) > 0:
            # If yes, use one up. This is a free move.
            s1_counts[char] -= 1
        else:
            # If no, we must add it. This costs 1.
            cost += 1
            
    return cost

print(cost('ABD','AABCCAD'))
print(cost('ABC','XYZ'))