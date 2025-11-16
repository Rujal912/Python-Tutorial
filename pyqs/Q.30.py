def time(n, x, s):
    single_mode_time = 0

    for i in s:
        time_for_one_nail = (i + x - 1) // x
        single_mode_time += time_for_one_nail


    if not s:
        dynamic_mode_time = 0
    else:
        dynamic_mode_time = max(s)

    return min(single_mode_time, dynamic_mode_time)

print(time(5,4,[2,2,4,1,1]))