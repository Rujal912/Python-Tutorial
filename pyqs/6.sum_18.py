def sum_18(n,array):
    best_pair = None
    max_product = -1
    for i in range(n):
        for j in range(i+1, n):
            # Check for a sum of 18
            if array[i] + array[j] == 18:
                
                if array[i] > array[j]:
                    current_pair = [array[i], array[j]]
                elif array[j] > array[i]:
                    current_pair = [array[j], array[i]]
                else:
                    continue

                product = current_pair[0] * current_pair[1]

                if product > max_product:
                    max_product = product
                    best_pair = current_pair
    return best_pair


print(sum_18(8,[11,1,2,8,10,11,15,7]))
print(sum_18(5,[20,16,2,1,5]))