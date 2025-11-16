# filter odd even
# define a function
# input
# list ---> [1,2,3,4,5,6,7]
# ouput ---> [[1,3,5,7], [2,4,6]]

def filter_odd_even(l):
    odd_nums = []
    even_nums = []
    for i in l:
        if i % 2 == 0:
            even_nums.append(i)
        else:
            odd_nums.append(i)
    output = [odd_nums, even_nums] # or return [odd_nums , even_nums]
    return output
    # return [odd_nums , even_nums] # wrong pattern
    # [[1, 3, 5, 7, 2, 4, 6]] not list in list

nums = [1, 2, 3, 4, 5, 6, 7]
print(filter_odd_even(nums))