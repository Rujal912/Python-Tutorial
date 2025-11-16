def sum_of_tall_building(n, a, d):
    total = 0
    for i in range(n):
        current_building_height = a[i]
        is_building_tall = True

        left_index = i-d

        if left_index >= 0:
            if current_building_height <= a[left_index]:
                is_building_tall = False

        right_index = i+d

        if right_index < n:
            if current_building_height <= a[right_index]:
                is_building_tall = False

        if is_building_tall:
            total += current_building_height
    return total

print(sum_of_tall_building(6,[1,3,2,1,5,4],2))
print(sum_of_tall_building(2,[2,1],1))