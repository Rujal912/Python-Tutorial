def count_distinct_bark(s):
    barking_events = s.split('.')
    unique_barks = set()

    for event in barking_events:
        if event != '':
            unique_barks.add(event)

    return len(unique_barks)

print(count_distinct_bark("B...B...BB...B....BBB"))
print(count_distinct_bark("BB.B.BB.BBB.B"))



# def count_distinct_dogs(s: str) -> int:
#     """
#     Counts the number of distinct barking patterns in a string.
#     """
#     # Step 1: Split the string by the '.' character to get all events.
#     barking_events = s.split('.')
    
#     # Step 2: Use a set to store only the unique barking patterns.
#     unique_barks = set()
    
#     # Loop through all the separated events.
#     for event in barking_events:
#         # We are only interested in actual barks, not the empty strings from '...'.
#         if event != '':
#             unique_barks.add(event)
            
#     # Step 3: The answer is the number of items in the set.
#     return len(unique_barks)









# Split the String by Silence (.)

# The input string uses . to separate different barking events. The first step is to split the string by . to get a list of all these events.

# Example: "B...BB...B" becomes ['B', '', '', 'BB', '', '', 'B']. Note that consecutive dots create empty strings in the list.

# Collect the Unique Barking Patterns

# The goal is to count distinct patterns. A set is the easiest way to do this because it automatically ignores duplicates.

# Create an empty set, for example unique_barks = set().

# Loop through the list you created in Step 1. For each item in the list:

# If the item is an actual bark (i.e., not an empty string ''), add it to your unique_barks set.

# Example: After looping through ['B', '', '', 'BB', '', '', 'B'], your set will be {'B', 'BB'}. The second 'B' is automatically ignored.

# Get the Final Count

# The number of distinct dog types is simply the number of items in your set.

# You can get this by finding the length of the set using len().

# Example: len({'B', 'BB'}) is 2.