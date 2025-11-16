def fellis_function(n):
    if n==0:
        return 1
    if n==1:
        return 1
    
    # Store the values of f(0) and f(1)
    f = [0] * (n + 1)
    f[0] = 1
    f[1] = 1

    MOD = 10**9 + 7

    # Calculate f(i) for i from 2 to n
    for i in range(2, n+1):

        term1 = f[i-1]
        term2 = (7*f[i-2]) % MOD
        term3 = (i//4) % MOD

        f[i] = (term1+term2+term3) % MOD

    return f[n]

print(fellis_function(3))
print(fellis_function(1))