def smallest_positive_loan(n,a):
    L = []
    for item in a:
        for no in item:
            L.append(no)
    
    counts = {}
    for loan in L:
        counts[loan] = counts.get(loan, 0) + 1

    unique_positive_loan = []
    for loan, count in counts.items():
        if loan > 0 and count == 1:
            unique_positive_loan.append(loan)
    
    if not unique_positive_loan:
        return 0
    else:
        return min(unique_positive_loan)
print(smallest_positive_loan(3,[[-1,1,3],[2,3,4],[3,4,5]]))