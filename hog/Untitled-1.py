def product(m,n):
    #m,n:positive integer
    if n==1:
        return m
    else:
        return product(m,n-1)+m
product(5,3)
    