def count_stair_ways(n):
    #base case
    if n==0:
        return 1
    elif n<0:
        return 0
    #recursive case
    else:
        with_1=count_stair_ways(n-1)
        with_2=count_stair_ways(n-2)
        return with_1+with_2

def count_k(n, k):
    """
    >>> count_k(3, 3) # 3, 2 + 1, 1 + 2, 1 + 1 + 1
    4
    >>> count_k(4, 4) # 4,3+1,1+3,2+2,1+3...
    8
    >>> count_k(10, 3) #3+3+3+1,3+2+...+..
    274
    >>> count_k(300, 1) # Only one step at a time
    1
    """
    #计数分区更像组合，这个更像排列
    #base case count_k(1,1) 1
    if (n==0)|(k==1):
        return 1
    elif n<0:
        return 0
    elif k==0:
        return 0
    #recursive case
    else:
        #iteration+recursion->A mn
        #stairs:3 max_step:3(k)
        i=k
        total=0
        while i>0:
            #i--first step,i视为走出的第一步，trying以i开始有多少种paths
            #按照recursion的思路，其实每一步都在1,2,3,....k中trying
            #这样的话1+2,2+1分别存在于两种情况
            #组合->Tree cursion
            #排列->iteration(keep track of first step and total)+recursion
            total=total+count_k(n-i,k)
            i-=1
        return total

count_k(3,3)
def even_weighted(s):
    """
    >>> x = [1, 2, 3, 4, 5, 6]
    >>> even_weighted(x)
    [0, 6, 20]
    """
    return [x*s.index(x) for x in s if s.index(x)%2==0]
def max_product(s):
    """Return the maximum product that can be formed using non-consecutive
    elements of s.
    >>> max_product([10,3,1,9,2]) # 10 * 9
    90
    >>> max_product([5,10,5,10,5]) # 5 * 5 * 5
    125
    >>> max_product([])
    1
    """
    #base case [2,3]
    if len(s)==0:
        return 1
    #recursive case
    else:
        #乘以当前元素或者不乘
        #non-consecutive,如果乘的话新list应该从下下个开始
        return max(max_product(s[2:])*s[0],max_product(s[1:]))
max_product([10,3,1,9,2])      