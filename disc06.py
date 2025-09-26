#question 1
def memory(n):
    #n will be modified in the child frame
    def modify(func):
        nonlocal n
        n=func(n)
        return n
    return modify

#question 2
def mystery(p,q):
    #p,q must not means as its name,argument p refers to the q in the diagram(because...p[1]..means p can't be int)
    p[1].extend(q)
    # Not q.append([p[1:]])..because of slice
    #slice create a new list,but refers to the list existed
    q.append(p[1:])

#call on p,q
p=[2,3]
q=[4,[p]]
mystery(q,p)


#question 3 Dictionary
def group_by(s,fn):
    """
        >>> group_by([12, 23, 14, 45], lambda p: p // 10)
        {1: [12, 14], 2: [23], 4: [45]}
        >>> group_by(range(-3, 4), lambda x: x * x)
        {9: [-3, 3], 4: [-2, 2], 1: [-1, 1], 0: [0]}
    """
    grouped={}
    for ele in s:
        key=fn(ele)
        if key in grouped.keys():
            #list mutation
            (grouped.get(key)).append(ele)
        else:
            grouped[key]=[ele]
    return grouped

t=group_by([12,23,14,45],lambda p:p//10)

#question 4:add this many
def add_this_many(x,el,s):
    #accourding to the times x occurs
    l=len(s)
    times=0
    for i in s:
        times+=1
        if i==x:
            #in case of unstoppable loop,especially for x==el
            if times>l:
                return s              
            s.append(el)
    return s
        


s=[1,2,4,2,1]
a=add_this_many(1,5,s)


#ITERATOR
#question 3.1
#iter--unpack the elements inside and contain them

#GENERATOR
#question 4.1

def filter(iterable, fn):
    """
        >>> is_even = lambda x: x % 2 == 0
        >>> list(filter(range(5), is_even)) # a list of the values yielded from the call to filter
            [0, 2, 4]
        >>> all_odd = (2*y-1 for y in range(5))
        >>> list(filter(all_odd, is_even))
            []
        >>> naturals = (n for n in range(1, 100))
        >>> s = filter(naturals, is_even)
        >>> next(s)
            2
        >>> next(s)
            4
    """
    for i in iterable:
        if fn(i):
            #if True
            yield i

#question 4.2
def merge(a,b):
    """
    >>> def sequence(start, step):
    ... while True:
    ... yield start
    ... start += step
    >>> a = sequence(2, 3) # 2, 5, 8, 11, 14, ...
    >>> b = sequence(3, 2) # 3, 5, 7, 9, 11, 13, 15, ...
    >>> result = merge(a, b) # 2, 3, 5, 7, 8, 9, 11, 13, 14, 15
    >>> [next(result) for _ in range(10)]
    [2, 3, 5, 7, 8, 9, 11, 13, 14, 15]
    """
    #yield minimum one in a or b
    #a,b are sequence(increse order)
    a_iter=iter(a)
    b_iter=iter(b)

    result_a=next(a_iter)
    result_b=next(b_iter)
    while True: 
        yield min(result_a,result_b)
        if min(result_a,result_b)==result_a:
            #minest one is from sequence a
            #special case,r_a==r_b
            if result_a==result_b:
                result_b=next(b_iter)
            result_a=next(a_iter)
            
        else:
            result_b=next(b_iter)

        


def sequence(start, step):
    while True:
        yield start
        start += step
a = sequence(2, 3) # 2, 5, 8, 11, 14, ...
b = sequence(3, 2) # 3, 5, 7, 9, 11, 13, 15, ...
result = merge(a, b) # 2, 3, 5, 7, 8, 9, 11, 13, 14, 15
e=[next(result) for _ in range(10)]


