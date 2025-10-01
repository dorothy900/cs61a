
def two_of_three(x, y, z):
    """Return a*a + b*b, where a and b are the two smallest members of the
    positive numbers x, y, and z.

    >>> two_of_three(1, 2, 3)
    5
    >>> two_of_three(5, 3, 1)
    10
    >>> two_of_three(10, 2, 8)
    68
    >>> two_of_three(5, 5, 5)
    50
    >>> # check that your code consists of nothing but an expression (this docstring)
    >>> # a return statement
    >>> import inspect, ast
    >>> [type(x).__name__ for x in ast.parse(inspect.getsource(two_of_three)).body[0].body]
    ['Expr', 'Return']
    """
    return (min(x,y,z)*min(x,y,z))+((x+y+z-max(x,y,z)-min(x,y,z))*(x+y+z-max(x,y,z)-min(x,y,z)))
#还有另一种解法，adding up 所有数字的平方，然后减去最大数的平方
a=two_of_three(1,2,3)
b=two_of_three(5,3,1)
c=two_of_three(10,2,8)
