def hailstone(n):
    """Print the hailstone sequence starting at n and return its
    length.

    >>> a = hailstone(10)
    10
    5
    16
    8
    4
    2
    1
    >>> a
    7
    """
    "*** YOUR CODE HERE ***"
    print(n)
    count=1
    while(n>1):
        if(n%2==0):
        #偶数
         n=n/2
        else:
        #奇数
         n=3*n+1
        print(int(n//1))
        count=count+1
    return count

a=hailstone(10)
print(a)