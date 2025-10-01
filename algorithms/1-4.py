def largest_factor(n):
    """Return the largest factor of n that is smaller than n.

    >>> largest_factor(15) # factors are 1, 3, 5
    5
    >>> largest_factor(80) # factors are 1, 2, 4, 5, 8, 10, 16, 20, 40
    40
    >>> largest_factor(13) # factor is 1 since 13 is prime
    1
    """
    "*** YOUR CODE HERE ***"
    flag=1
    num=n
    while flag==1:
    #从大到小依次取余，出现2~n-1间能取余为0说明非质数
     num=num-1
     if(n%(num)==0):
        #非质数，并且这个是largest factor
        flag==0
        return num
     else:
        #继续往下找，直到等于1
        if(num==1):
           return 1
largest_factor(15)
largest_factor(80)
largest_factor(13)
#跟homework思路一样！！！