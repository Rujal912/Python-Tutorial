def calculate_stock_value(s):
    total_value = 0

    product_list = s.split(';')

    for product_string in product_list:
        details = product_string.split(':')

        price_str = details[1]
        quantity_str = details[2]

        value = int(price_str) * int(quantity_str)

        total_value += value
    return total_value

print(calculate_stock_value("Apple:250:10;Banana:120:15;Orange:300:5"))



# def calculate_stock_value(s: str) -> int:
#     """
#     Parses a formatted string of products to calculate the total stock value.
#     """
#     # Step 2: Initialize a total.
#     total_value = 0
    
#     # Step 1: Split the main string into a list of product strings.
#     product_list = s.split(';')
    
#     # Step 3: Loop through each product string in the list.
#     for product_string in product_list:
#         # Example product_string: "Apple:250:10"
        
#         # Step 4: Extract the details for the current product.
#         details = product_string.split(':')
#         # Example details: ['Apple', '250', '10']
        
#         price_str = details[1]
#         quantity_str = details[2]
        
#         # Convert price and quantity from strings to integers and calculate the value.
#         value = int(price_str) * int(quantity_str)
        
#         # Step 5: Add this product's value to the running total.
#         total_value += value
        
#     # Step 6: Return the final total.
#     return total_value

# # --- Example from the problem ---
# input_string = "Apple:250:10;Banana:120:15;Orange:300:5"
# output = calculate_stock_value(input_string)
# print(f"Input: '{input_string}'")
# print(f"Output: {output}")




















# Of course. This problem is about processing a specially formatted string to calculate a total value. The logic involves breaking the string down in two steps.

# The approach is to first split the main string by semicolons (;) to get each product's data. Then, for each product, split its data by colons (:) to get the price and quantity, multiply them, and add the result to a running total.

# ## ⚙️ The Approach: Step-by-Step
# Split the String into Products

# The input string is one long line with products separated by a semicolon (;). The first step is to split this string by the ; to get a list of individual product strings.

# Example: "Apple:250:10;Banana:120:15;Orange:300:5" becomes ['Apple:250:10', 'Banana:120:15', 'Orange:300:5'].

# Initialize a Total

# Create a variable to store the final answer and set it to zero.

# total_value = 0

# Loop Through Each Product

# Use a for loop to go through the list of product strings you created in Step 1.

# Extract Details and Calculate Value

# Inside the loop, for each product_string (e.g., "Apple:250:10"):

# Split it by the colon (:) to get its parts. This will give you a new list, for example: ['Apple', '250', '10'].

# The price is the second item ('250'), which is at index 1.

# The quantity is the third item ('10'), which is at index 2.

# Important: These values are currently strings. You must convert them to numbers (integers) using int() before you can do math with them.

# Calculate the value for this product: value = int('250') * int('10').

# Add to the Total

# Add the value you just calculated to your total_value.

# Return the Final Total

# After the loop has finished processing all the products, the total_value will hold the final answer. Return it.