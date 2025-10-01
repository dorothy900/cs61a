import operator
class A():
    def __init__(self, x):
        self.x = x
    def __repr__(self):
        return self.x
    def __str__(self):
        return self.x * 2
class B():
    def __init__(self):
        print("boo!")
        self.a = []
    def add_a(self, a):
        self.a.append(a)
    def __repr__(self):
        print(len(self.a))
        ret = ""
        for a in self.a:
            ret += str(a)
        return ret

class Link:
    empty = ()
    def __init__(self, first, rest=empty):
        assert rest is Link.empty or isinstance(rest, Link)
        self.first = first
        self.rest = rest
    def __repr__(self):
        if self.rest:
            rest_str = ', ' + repr(self.rest)
        else:
            rest_str = ''
        return 'Link({0}{1})'.format(repr(self.first), rest_str)
    def __str__(self):
        string = '<'
        while self.rest is not Link.empty:
            string += str(self.first) + ' '
            self = self.rest
        return string + str(self.first) + '>'

def sum_nums(lnk):
    """
    >>> a = Link(1, Link(6, Link(7)))
    >>> sum_nums(a)
    14
    """
    #base case
    if lnk is Link.empty:
        return 0
    else:
        #recursive
        return lnk.first+sum_nums(lnk.rest)
def multiply_lnks(lst_of_lnks):
    """
    >>> a = Link(2, Link(3, Link(5)))
    >>> b = Link(6, Link(4, Link(2)))
    >>> c = Link(4, Link(1, Link(0, Link(2))))
    >>> p = multiply_lnks([a, b, c])
    >>> p.first
    48
    >>> p.rest.first
    12
    >>> p.rest.rest.rest is Link.empty
    True
    """
# Note: you might not need all lines in this skeleton code
    current_elements=[lnk.first for lnk in lst_of_lnks]
    first=1
    #linked list 是 mutable，但此处不太好改Linked list(删除前面的内容),所以就没改原本的lnk
    lst_of_lnks_rest=[]
    for element in current_elements:
        first=first*element
    for lnk in lst_of_lnks:
        lnk=lnk.rest
        #base case:about to hit the empty!
        if lnk is Link.empty:
            return Link(first,Link.empty)      
        lst_of_lnks_rest.append(lnk)
    return Link(first,multiply_lnks(lst_of_lnks_rest))

def filter_link(link, f):
    """
    >>> link = Link(1, Link(2, Link(3)))
    >>> g = filter_link(link, lambda x: x % 2 == 0)
    >>> next(g)
    2
    >>> list(filter_link(link, lambda x: x % 2 != 0))
    [1, 3]
    """
    while link is not Link.empty:
        if f(link.first):
            yield link.first
        #not recursion here!
        link=link.rest


class Tree:
    def __init__(self, label, branches=[]):
        for b in branches:
            assert isinstance(b, Tree)
        self.label = label
        self.branches = branches
    def is_leaf(self):
        return not self.branches
def make_even(t):
    """
    >>> t = Tree(1, [Tree(2, [Tree(3)]), Tree(4), Tree(5)])
    >>> make_even(t)
    >>> t.label
    2
    >>> t.branches[0].branches[0].label
    4
    """
    #base case
    if t.is_leaf():
        if t.label%2==1:
            #odd
            t.label+=1
    #recursive
    else:
        #curr_node
        if t.label%2==1:
            #odd
            t.label+=1
        #branches
        for b in t.branches:
            make_even(b)

def square_tree(t):
    """Mutates a Tree t by squaring all its elements."""
    """
    >>> t = Tree(1, [Tree(2, [Tree(3)]), Tree(4), Tree(5)])
    >>> square_tree(t)
    >>> t
    Tree(1, [Tree(4, [Tree(9)]), Tree(16), Tree(25)])
    """
    #base case
    if t.is_leaf():
        t.label=t.label*t.label
    #recursive
    else:
        t.label=t.label*t.label
        for b in t.branches:
            square_tree(b)

def mul(a,b):
    return a*b

def combine_tree(t1, t2, combiner):
    """
    >>> a = Tree(1, [Tree(2, [Tree(3)])])
    >>> b = Tree(4, [Tree(5, [Tree(6)])])
    >>> combined = combine_tree(a, b, mul)
    >>> combined.label
    4
    >>> combined.branches[0].label
    10
    """
    #base case
    if (t1.is_leaf()) and (t2.is_leaf()):
        return Tree(combiner(t1.label,t2.label))
    #recursive
    else:
        bs=[combine_tree(b1, b2, combiner) for b1 in t1.branches for b2 in t2.branches]
        return Tree(combiner(t1.label,t2.label),bs)

def alt_tree_map(t, map_fn):
    """
    结果已测试过,因为之前class Tree没写repr产生错误,实际上是通过的
    """
    """
    >>> t = Tree(1, [Tree(2, [Tree(3)]), Tree(4)])
    >>> negate = lambda x: -x
    >>> alt_tree_map(t, negate)
    Tree(-1, [Tree(2, [Tree(-3)]), Tree(4)])
    """
    #base case(mutate odd)
    if t.is_leaf():
        return Tree(map_fn(t.label))
    #recursive:only process odd level
    else:
        bs=[]
        for b in t.branches:
            #even level
            for grandchild in b.branches:
                #odd
                branch=alt_tree_map(grandchild, map_fn)
                bs.append(Tree(b.label,[branch]))
        return Tree(map_fn(t.label),bs)
    
def find_paths(t, entry):
    """
    >>> tree_ex = Tree(2, [Tree(7, [Tree(3), Tree(6, [Tree(5), Tree(11)])]), Tree(1, [Tree(5)])])
    >>> find_paths(tree_ex, 5)
    [[2, 7, 6, 5], [2, 1, 5]]
    >>> find_paths(tree_ex, 12)
    []
    """
    paths=[]
    #base case
    if t.label==entry:
        paths.append([t.label])
    #recursive:将当前node的label 和 已经找到的each path 拼接起来
    #如果有能到达entry的路径，说明当前node.label应该被记住
    else:
        for b in t.branches:
            finded=find_paths(b,entry)
            for path in finded:
                #path [2,3]->[1,2,3],extend return None!!!
                path.insert(0,t.label)    
                paths.append(path)
    return paths
        


            
