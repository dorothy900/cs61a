HW_SOURCE_FILE=__file__


def num_eights(x):
    """Returns the number of times 8 appears as a digit of x.

    >>> num_eights(3)
    0
    >>> num_eights(8)
    1
    >>> num_eights(88888888)
    8
    >>> num_eights(2638)
    1
    >>> num_eights(86380)
    2
    >>> num_eights(12345)
    0
    >>> from construct_check import check
    >>> # ban all assignment statements
    >>> check(HW_SOURCE_FILE, 'num_eights',
    ...       ['Assign', 'AugAssign'])
    True
    """
    "*** YOUR CODE HERE ***"
    #base case:个位数的检定
    if (x//10==0)&(x%10!=0):
        if x==8:
            return 1
        else:
            return 0
    else:
        #recursive case 278,前面是8的位数&本位如果8+1
        if x%10==8:
            return num_eights(x//10)+1
        else:
            return num_eights(x//10)


def pingpong(n):
    """Return the nth element of the ping-pong sequence.

    >>> pingpong(8)
    8
    >>> pingpong(10)
    6
    >>> pingpong(15)
    1
    >>> pingpong(21)
    -1
    >>> pingpong(22)
    -2
    >>> pingpong(30)
    -2
    >>> pingpong(68)
    0
    >>> pingpong(69)
    -1
    >>> pingpong(80)
    0
    >>> pingpong(81)
    1
    >>> pingpong(82)
    0
    >>> pingpong(100)
    -6
    >>> from construct_check import check
    >>> # ban assignment statements
    >>> check(HW_SOURCE_FILE, 'pingpong', ['Assign', 'AugAssign'])
    True
    """
    "*** YOUR CODE HERE ***"
    #to keep track of more variables:
    #base case
    #逆转，这里的recursion当前的结果+以后所有结果的抽象
    def pingpongHelper(i,result,dir):
        if i==n:
            return result
        else:
            if (i%8==0)|(num_eights(i)):
                return pingpongHelper(i+1,result-dir,-dir)
            else:
                return pingpongHelper(i+1,result+dir,dir)
    return pingpongHelper(1,1,1)
pingpong(10)
    





def missing_digits(n):
    """Given a number a that is in sorted, increasing order,
    return the number of missing digits in n. A missing digit is
    a number between the first and last digit of a that is not in n.
    >>> missing_digits(1248) # 3, 5, 6, 7
    4
    >>> missing_digits(1122) # No missing numbers
    0
    >>> missing_digits(123456) # No missing numbers
    0
    >>> missing_digits(3558) # 4, 6, 7
    3
    >>> missing_digits(35578) # 4, 6
    2
    >>> missing_digits(12456) # 3
    1
    >>> missing_digits(16789) # 2, 3, 4, 5
    4
    >>> missing_digits(19) # 2, 3, 4, 5, 6, 7, 8
    7
    >>> missing_digits(4) # No missing numbers between 4 and 4
    0
    >>> from construct_check import check
    >>> # ban while or for loops
    >>> check(HW_SOURCE_FILE, 'missing_digits', ['While', 'For'])
    True
    """
    "*** YOUR CODE HERE ***"
    #base case 1:个位数
    #n is positive
    if n<10:
        return 0
    #recursive case 19,差距大于1
    elif ((n%10)-((n//10)%10))>1:
        return missing_digits(n//10)+((n%10)-((n//10)%10)-1)
    #recursive case 1122,差距等于1
    else:
        return missing_digits(n//10)



def next_largest_coin(coin):
    """Return the next coin. 
    >>> next_largest_coin(1)
    5
    >>> next_largest_coin(5)
    10
    >>> next_largest_coin(10)
    25
    >>> next_largest_coin(2) # Other values return None
    """
    if coin == 1:
        return 5
    elif coin == 5:
        return 10
    elif coin == 10:
        return 25


def count_coins(total):
    """Return the number of ways to make change for total using coins of value of 1, 5, 10, 25.
    >>> count_coins(15)
    6
    >>> count_coins(10)
    4
    >>> count_coins(20)
    9
    >>> count_coins(100) # How many ways to make change for a dollar?
    242
    >>> from construct_check import check
    >>> # ban iteration
    >>> check(HW_SOURCE_FILE, 'count_coins', ['While', 'For'])                                          
    True
    """
    "*** YOUR CODE HERE ***"
    def make_change(total,coin):
        #Tree recursion
        #base case
        if total==0:
            return 1
        elif total<0:
            return 0
        elif (coin is None):
            return 0
        #recursive case 6
        else:
            with_coin=make_change(total-coin,coin)
            without_coint=make_change(total,next_largest_coin(coin))
            return with_coin+without_coint

    return make_change(total,1)       
count_coins(5)
        


from operator import sub, mul

def make_anonymous_factorial():
    """Return the value of an expression that computes factorial.

    >>> make_anonymous_factorial()(5)
    120
    >>> from construct_check import check
    >>> # ban any assignments or recursion
    >>> check(HW_SOURCE_FILE, 'make_anonymous_factorial', ['Assign', 'AugAssign', 'FunctionDef', 'Recursion'])
    True
    """
    #参考Y-container(function name--f作为Argument)
    return lambda n:(lambda f,x:1 if x==1 else f(f,x-1)*x)(lambda f,x:1 if x==1 else f(f,x-1)*x,n)

def is_prime(n):
    def prime_helper(i):
        #base case 素数 5,7
        #非素数，偶数：4,10
        if n==1:
            return False
        elif i==1:
            return True
        elif (n%i==0):
            return False
        else:
            return prime_helper(i-1)
               
    return prime_helper(n-1)
print(is_prime(16))


