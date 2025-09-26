from operator import add, sub

def a_plus_abs_b(a, b):
    """Return a+abs(b), but without calling abs.

    >>> a_plus_abs_b(2, 3)
    
    5
    >>> a_plus_abs_b(2, -3)
    5
    >>> # a check that you didn't change the return statement!
    >>> import inspect, re
    >>> re.findall(r'^\s*(return .*)', inspect.getsource(a_plus_abs_b), re.M)
    ['return f(a, b)']
    """
    def calculator1(a,b):
        return a+b
    def calculator2(a,b):
        return a-b
    
    if b < 0:
     #注意题目一开始导入了add,sub，所以不需要自己去写加减法   f = calculator2 
      f=sub
    else:
      f=add
    return f(a, b) #f在这里是function,因为用到了call expression的格式
c=a_plus_abs_b(2,-3)
d=a_plus_abs_b(2,3)

