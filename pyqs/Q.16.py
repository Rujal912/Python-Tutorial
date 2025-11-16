def min_fuel_cost(N, P, Q):
    fuel_price = 75

    cost_per_bus = P * fuel_price
    cost_per_shuttle = Q * fuel_price

    num_full_buses = N//80
    cost_for_bulk = num_full_buses*cost_per_bus

    people_remaining = N % 80
    cost_for_remainder = 0

    if people_remaining > 0:
        cost_using_one_more_bus = cost_per_bus

        num_shuttles_needed = (people_remaining + 7) // 8
        cost_using_shuttles = num_shuttles_needed * cost_per_shuttle

        cost_for_remainder = min(cost_using_one_more_bus, cost_using_shuttles)
    
    total_cost = cost_for_bulk + cost_for_remainder
    return total_cost

print(min_fuel_cost(240,50,8))
print(min_fuel_cost(95,60,10))



    # FUEL_PRICE = 75
    # cost_per_bus = P * FUEL_PRICE
    # cost_per_shuttle = Q * FUEL_PRICE

    # # Start with the cost for all the full buses.
    # total_cost = (N // 80) * cost_per_bus

    # # Calculate the cost for the remaining people, if any.
    # people_remaining = N % 80
    # if people_remaining > 0:
    #     # Calculate the cost if we use shuttles.
    #     num_shuttles = (people_remaining + 7) // 8
    #     cost_using_shuttles = num_shuttles * cost_per_shuttle

    #     # Add the cheaper of the two options (one more bus vs. shuttles).
    #     total_cost += min(cost_per_bus, cost_using_shuttles)

    # return total_cost