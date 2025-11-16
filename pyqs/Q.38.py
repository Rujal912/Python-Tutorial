# def flipkart(n):
#     a = 0
#     b = 0
#     c = 1
#     for i in range(3, n):
#         nextnumber = a + b + c
#         a = b
#         b = c
#         c = nextnumber
#     return c

# print(flipkart(11))

# def right_angle(n):
#     for i in range(1,n+1):
#         for j in range(i):
#             print('*', end='')

# def print_right_triangle_ij(height):
#     """Prints a right-angle triangle using nested loops with i and j."""
#     # The outer loop with 'i' controls the number of rows.
#     for i in range(1, height + 1):
        
#         # The inner loop with 'j' controls the number of stars in each row.
#         # This loop runs 'i' times.
#         for j in range(i):
#             # Print a star, but use end='' to prevent moving to a new line.
#             print('*', end='')
            
#         # After the inner loop finishes printing all stars for a row,
#         # print a blank line to move the cursor to the next row.
#         print()
# print_right_triangle_ij(5)








def is_prime(num):
    """
    Checks if a given number is prime.
    """
    # Prime numbers must be greater than 1.
    if num <= 1:
        return False
        
    # Loop from 2 up to the number just before our input number.
    for i in range(2, num):
        # Check for divisibility.
        # If the number is divisible by any 'i', it's not prime.
        if num % i == 0:
            return False
            
    # If the loop finishes without finding any divisors, the number is prime.
    return True

print(is_prime(7))