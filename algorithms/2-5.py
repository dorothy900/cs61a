def sum_digits(y):
    """Sum all the digits of y.

    >>> sum_digits(10) # 1 + 0 = 1
    1
    >>> sum_digits(4224) # 4 + 2 + 2 + 4 = 12
    12
    >>> sum_digits(1234567890)
    45
    >>> a = sum_digits(123) # make sure that you are using return rather than print
    >>> a
    6
    """
    "*** YOUR CODE HERE ***"
    n=10
    sum=0
    while y%n or y//n :
        #循环直到y到最大位数
        # y//n确定最大位数，但当y<10时，y//n结果为0，所以例如222，12等一定会忽略掉最前面的这位数字
        #所以y%n去判断残余的首位数是否为0，不为0，余数一定存在，使while能进行下去
        result=y%n
        y=y//n
        sum=sum+result
    return sum

def double_eights(n):
    """Return true if n has two eights in a row.
    >>> double_eights(8)
    False
    >>> double_eights(88)
    True
    >>> double_eights(2882)
    True
    >>> double_eights(880088)
    True
    >>> double_eights(12345)
    False
    >>> double_eights(80808080)
    False
    """
    "*** YOUR CODE HERE ***"
    #8需要连续,lastRemainder标记上一个余数
    lastRemainder=0
    while n//10 or n%10:
        #计算当前的余数
        if n%10==8 and lastRemainder==8:
            return True
        #将这次余数作为下一次比较的lastRemainder,并且decrease number去计算下一级remaider，像剥橘子一样，让更高位逐渐拉扯下来
        lastRemainder=n%10
        n=n//10
    return False
