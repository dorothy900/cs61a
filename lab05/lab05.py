def couple(s, t):
    """Return a list of two-element lists in which the i-th element is [s[i], t[i]].

    >>> a = [1, 2, 3]
    >>> b = [4, 5, 6]
    >>> couple(a, b)
    [[1, 4], [2, 5], [3, 6]]
    >>> c = ['c', 6]
    >>> d = ['s', '1']
    >>> couple(c, d)
    [['c', 's'], [6, '1']]
    """
    assert len(s) == len(t)
    "*** YOUR CODE HERE ***"
    list=[]
    for i in range(len(s)):
        element=[]
        element.append(s[i])
        element.append(t[i])
        list.append(element)
    return list

from math import sqrt
def distance(city_a, city_b):
    """
    >>> city_a = make_city('city_a', 0, 1)
    >>> city_b = make_city('city_b', 0, 2)
    >>> distance(city_a, city_b)
    1.0
    >>> city_c = make_city('city_c', 6.5, 12)
    >>> city_d = make_city('city_d', 2.5, 15)
    >>> distance(city_c, city_d)
    5.0
    """
    "*** YOUR CODE HERE ***"
    #欧式距离 (lati(a)-lati(b))**-(lont(a)-lont(b))**
    return sqrt(pow((get_lat(city_a)-get_lat(city_b)),2)+pow((get_lon(city_a)-get_lon(city_b)),2))

def closer_city(lat, lon, city_a, city_b):
    """
    Returns the name of either city_a or city_b, whichever is closest to
    coordinate (lat, lon). If the two cities are the same distance away
    from the coordinate, consider city_b to be the closer city.

    >>> berkeley = make_city('Berkeley', 37.87, 112.26)
    >>> stanford = make_city('Stanford', 34.05, 118.25)
    >>> closer_city(38.33, 121.44, berkeley, stanford)
    'Stanford'
    >>> bucharest = make_city('Bucharest', 44.43, 26.10)
    >>> vienna = make_city('Vienna', 48.20, 16.37)
    >>> closer_city(41.29, 174.78, bucharest, vienna)
    'Bucharest'
    """
    "*** YOUR CODE HERE ***"
    #construct this lat,lon as a new city
    virtual_city=make_city('virtual',lat,lon)
    #which distance is nearest
    if distance(virtual_city,city_a)<distance(virtual_city,city_b):
        #距离city_a更近
        return get_name(city_a)
    else:
        return get_name(city_b)



def check_city_abstraction():
    """
    There's nothing for you to do for this function, it's just here for the extra doctest
    >>> change_abstraction(True)
    >>> city_a = make_city('city_a', 0, 1)
    >>> city_b = make_city('city_b', 0, 2)
    >>> distance(city_a, city_b)
    1.0
    >>> city_c = make_city('city_c', 6.5, 12)
    >>> city_d = make_city('city_d', 2.5, 15)
    >>> distance(city_c, city_d)
    5.0
    >>> berkeley = make_city('Berkeley', 37.87, 112.26)
    >>> stanford = make_city('Stanford', 34.05, 118.25)
    >>> closer_city(38.33, 121.44, berkeley, stanford)
    'Stanford'
    >>> bucharest = make_city('Bucharest', 44.43, 26.10)
    >>> vienna = make_city('Vienna', 48.20, 16.37)
    >>> closer_city(41.29, 174.78, bucharest, vienna)
    'Bucharest'
    >>> change_abstraction(False)
    """


# Treat all the following code as being behind an abstraction layer, you shouldn't need to look at it!

def make_city(name, lat, lon):
    """
    >>> city = make_city('Berkeley', 0, 1)
    >>> get_name(city)
    'Berkeley'
    >>> get_lat(city)
    0
    >>> get_lon(city)
    1
    """
    if change_abstraction.changed:
        return {"name" : name, "lat" : lat, "lon" : lon}
    else:
        return [name, lat, lon]

def get_name(city):
    """
    >>> city = make_city('Berkeley', 0, 1)
    >>> get_name(city)
    'Berkeley'
    """
    if change_abstraction.changed:
        return city["name"]
    else:
        return city[0]

def get_lat(city):
    """
    >>> city = make_city('Berkeley', 0, 1)
    >>> get_lat(city)
    0
    """
    if change_abstraction.changed:
        return city["lat"]
    else:
        return city[1]

def get_lon(city):
    """
    >>> city = make_city('Berkeley', 0, 1)
    >>> get_lon(city)
    1
    """
    if change_abstraction.changed:
        return city["lon"]
    else:
        return city[2]

def change_abstraction(change):
    change_abstraction.changed = change

change_abstraction.changed = False


def berry_finder(t):
    """Returns True if t contains a node with the value 'berry' and 
    False otherwise.

    >>> scrat = tree('berry')
    >>> berry_finder(scrat)
    True
    >>> sproul = tree('roots', [tree('branch1', [tree('leaf'), tree('berry')]), tree('branch2')])
    >>> berry_finder(sproul)
    True
    >>> numbers = tree(1, [tree(2), tree(3, [tree(4), tree(5)]), tree(6, [tree(7)])])
    >>> berry_finder(numbers)
    False
    >>> t = tree(1, [tree('berry',[tree('not berry')])])
    >>> berry_finder(t)
    True
    """
    "*** YOUR CODE HERE ***"
    #寻找每一个分支是否有浆果(tree processing)
    #base case:leaf
    if is_leaf(t):
        if label(t)=='berry':
            return True
        else:
            return False
    else:
        #recursive case
        #current node is berry?
        if label(t)=='berry':
            return True
        else:
            #current node is not a berry
            return any([berry_finder(b) for b in branches(t)])


def sprout_leaves(t, leaves):
    """Sprout new leaves containing the data in leaves at each leaf in
    the original tree t and return the resulting tree.

    >>> t1 = tree(1, [tree(2), tree(3)])
    >>> print_tree(t1)
    1
      2
      3
    >>> new1 = sprout_leaves(t1, [4, 5])
    >>> print_tree(new1)
    1
      2
        4
        5
      3
        4
        5

    >>> t2 = tree(1, [tree(2, [tree(3)])])
    >>> print_tree(t2)
    1
      2
        3
    >>> new2 = sprout_leaves(t2, [6, 1, 2])
    >>> print_tree(new2)
    1
      2
        3
          6
          1
          2
    """
    "*** YOUR CODE HERE ***"
    #叶子抽芽(create new tree)
    #base case:current node is exactly a leaf
    if is_leaf(t):
        #produce a new tree:
        return tree(label(t),[tree(i) for i in leaves])
    #recursive case:
    else:
        bs=[sprout_leaves(b,leaves) for b in branches(t)]
        return tree(label(t),bs)

# Abstraction tests for sprout_leaves and berry_finder
def check_abstraction():
    """
    There's nothing for you to do for this function, it's just here for the extra doctest
    >>> change_abstraction(True)
    >>> scrat = tree('berry')
    >>> berry_finder(scrat)
    True
    >>> sproul = tree('roots', [tree('branch1', [tree('leaf'), tree('berry')]), tree('branch2')])
    >>> berry_finder(sproul)
    True
    >>> numbers = tree(1, [tree(2), tree(3, [tree(4), tree(5)]), tree(6, [tree(7)])])
    >>> berry_finder(numbers)
    False
    >>> t = tree(1, [tree('berry',[tree('not berry')])])
    >>> berry_finder(t)
    True
    >>> t1 = tree(1, [tree(2), tree(3)])
    >>> print_tree(t1)
    1
      2
      3
    >>> new1 = sprout_leaves(t1, [4, 5])
    >>> print_tree(new1)
    1
      2
        4
        5
      3
        4
        5

    >>> t2 = tree(1, [tree(2, [tree(3)])])
    >>> print_tree(t2)
    1
      2
        3
    >>> new2 = sprout_leaves(t2, [6, 1, 2])
    >>> print_tree(new2)
    1
      2
        3
          6
          1
          2
    >>> change_abstraction(False)
    """


def coords(fn, seq, lower, upper):
    """
    >>> seq = [-4, -2, 0, 1, 3]
    >>> fn = lambda x: x**2
    >>> coords(fn, seq, 1, 9)
    [[-2, 4], [1, 1], [3, 9]]
    """
    "*** YOUR CODE HERE ***"
    #if 筛选list
    #[x for x in data if condition]
    return [[x,fn(x)] for x in seq if fn(x) in range(lower,upper+1)]

import itertools
def riffle(deck):
    """Produces a single, perfect riffle shuffle of DECK, consisting of
    DECK[0], DECK[M], DECK[1], DECK[M+1], ... where M is position of the
    second half of the deck.  Assume that len(DECK) is even.
    >>> riffle([3, 4, 5, 6])
    [3, 5, 4, 6]
    >>> riffle(range(20))
    [0, 10, 1, 11, 2, 12, 3, 13, 4, 14, 5, 15, 6, 16, 7, 17, 8, 18, 9, 19]
    """
    "*** YOUR CODE HERE ***"
    #list comprehension支持if-else
    #current list长度为even，access开头
    #current list长度odd,访问中间
    #[exp1 if condition else exp2 for x in data]

    #解法1
    #zip:使list的每个element由begining,middle组成，且element递增，e.g[(0,2),(1,3)]每个数字是index
    #为了使list的元素转化为单个，使用itertools下的方法
    return [deck[i] for i in list(itertools.chain.from_iterable(zip(range(0,len(deck)//2),range(len(deck)//2,len(deck)))))]
    #解法2：lab05后半
    return [deck[(i%2)*(len(deck)//2)+i//2] for i in range(len(deck))]

def add_trees(t1, t2):
    """
    >>> numbers = tree(1,
    ...                [tree(2,
    ...                      [tree(3),
    ...                       tree(4)]),
    ...                 tree(5,
    ...                      [tree(6,
    ...                            [tree(7)]),
    ...                       tree(8)])])
    >>> print_tree(add_trees(numbers, numbers))
    2
      4
        6
        8
      10
        12
          14
        16
    >>> print_tree(add_trees(tree(2), tree(3, [tree(4), tree(5)])))
    5
      4
      5
    >>> print_tree(add_trees(tree(2, [tree(3)]), tree(2, [tree(3), tree(4)])))
    4
      6
      4
    >>> print_tree(add_trees(tree(2, [tree(3, [tree(4), tree(5)])]), \
    tree(2, [tree(3, [tree(4)]), tree(5)])))
    4
      6
        8
        5
      5
    """
    "*** YOUR CODE HERE ***"
    #本想尝试用Helper记忆被zip剪出去落单的slice，但是没有奏效,只要有zip,下一层的t1,t2一定会被裁剪掉...只要zip一次slice就会在后面消失
    #实在不会了，50%通过
    #def add_treesHelper(t1,t2,forgetTree1,forgetTree2):
        #base case:[2,[]],[3,[]]->zip
    #    if (is_leaf(t1))&(is_leaf(t2)):
        #防止tree1 1node,tree2 2nodes
    #        return tree(label(t1)+label(t2))        
    #base case:[],[3,[2,[]]]   
    #    elif (t1==[])&(t2!=[]):
    #        return t2
    #    elif (t1!=[])&(t2==[]):
     #       return t1
    #recursive case
    #    else:
        #tree1:tree(2)  tree2:tree(3,[tree(4),tree(5)])
        #[2,[]]   [3,'[4,[]]]','[5,[]]']
    #        if (branches(t1)!=[])&(branches(t2)!=[]):
     #           bs=[add_treesHelper(b1,b2,t1,t2) for b1,b2 in list(zip(branches(t1),branches(t2)))]
     #           return tree(label(t1)+label(t2),bs)
    #        elif (branches(t1)==[]):
    #            return tree(label(t1)+label(t2),branches(forgetTree2))
    #        else:
     #           return tree(label(t1)+label(t2),branches(t2))
    #return add_treesHelper(t1,t2,t1,t2)
    def add_treesHelper(b1,b2):
        if not b1:
            return b2
        elif not b2:
            return b1
        else:
            first=add_trees(label(b1),label(b2))
            rest=add_treesHelper(branches(b1),branches(b2))
            return tree(first,rest)
    current_node=label(t1)+label(t2)
    rest_part=add_treesHelper(branches(t1),branches(t2))
    return tree(current_node,rest_part)


def build_successors_table(tokens):
    """Return a dictionary: keys are words; values are lists of successors.

    >>> text = ['We', 'came', 'to', 'investigate', ',', 'catch', 'bad', 'guys', 'and', 'to', 'eat', 'pie', '.']
    >>> table = build_successors_table(text)
    >>> sorted(table)
    [',', '.', 'We', 'and', 'bad', 'came', 'catch', 'eat', 'guys', 'investigate', 'pie', 'to']
    >>> table['to']
    ['investigate', 'eat']
    >>> table['pie']
    ['.']
    >>> table['.']
    ['We']
    """
    table = {}
    prev = '.'
    for word in tokens:
        if prev not in table:
            "*** YOUR CODE HERE ***"
            #以prev为参考(key)，将目前的word放进prev的后缀词里。for中对整个句子处理
            #没有key时new list
            table[prev]=[]
        "*** YOUR CODE HERE ***"
        #list中添加词
        table[prev].append(word)
        prev = word
    return table

def construct_sent(word, table):
    """Prints a random sentence starting with word, sampling from
    table.

    >>> table = {'Wow': ['!'], 'Sentences': ['are'], 'are': ['cool'], 'cool': ['.']}
    >>> construct_sent('Wow', table)
    'Wow!'
    >>> construct_sent('Sentences', table)
    'Sentences are cool.'
    """
    import random
    result = ''
    while word not in ['.', '!', '?']:
        "*** YOUR CODE HERE ***"
        #非结束符号
        #由当前word组成句子
        next=random.choice(table[word])
        result+=word
        result+=" "
        word=next
    return result.strip() + word

def shakespeare_tokens(path='shakespeare.txt', url='http://composingprograms.com/shakespeare.txt'):
    """Return the words of Shakespeare's plays as a list."""
    import os
    from urllib.request import urlopen
    if os.path.exists(path):
        return open(path, encoding='ascii').read().split()
    else:
        shakespeare = urlopen(url)
        return shakespeare.read().decode(encoding='ascii').split()

# Uncomment the following two lines
#tokens = shakespeare_tokens()
#table = build_successors_table(tokens)

def random_sent():
    import random
    return construct_sent(random.choice(table['.']), table)


#discussion05
def height(t):
    """Return the height of a tree.
    >>> t = tree(3, [tree(5, [tree(1)]), tree(2)])
    >>> height(t)
    2
    """
    if is_leaf(t):
        return 0
    else:
        potentials=[height(b)+1 for b in branches(t)]
        return max(potentials)
   
def max_path_sum(t):
    """Return the maximum path sum of the tree.
    >>> t = tree(1, [tree(5, [tree(1), tree(3)]), tree(10)])
    >>> max_path_sum(t)
    11
    """
    if is_leaf(t):
        return label(t)
    else:
        potentials=[max_path_sum(b)+label(t) for b in branches(t)]
        return max(potentials)

def square_tree(t):
    """Return a tree with the square of every element in t
>>> numbers = tree(1,
... [tree(2,
... [tree(3),
... tree(4)]),
... tree(5,
... [tree(6,
... [tree(7)]),
... tree(8)])])
>>> print_tree(square_tree(numbers))
1
4
9
16
25
36
49
64
""" 
    #create a new tree
    if is_leaf(t):
        return tree(pow(label(t),2))
    else:
        bs=[square_tree(b) for b in branches(t)]
        return tree(pow(label(t),2),bs)
def find_path(tree, x):
    """
>>> t = tree(2, [tree(7, [tree(3), tree(6, [tree(5), tree(11)])] ), tree(15)])
>>> find_path(t, 5)
[2, 7, 6, 5]
>>> find_path(t, 10) # returns None
"""
    def pathHelper(t,x,path=[]):
        #base case
        if label(t)==x:
            return path+[label(t)]
        #recursive case
        else:
            for b in branches(t):
                pathHelper(b,x,path+[label(t)])

    return pathHelper(tree,x,[])
def find_path(tree, x):
    """
    >>> t = tree(2, [tree(7, [tree(3), tree(6, [tree(5), tree(11)])] ), tree(15)])
    >>> find_path(t, 5)
            [2, 7, 6, 5]
    >>> find_path(t, 10) # returns None
    """
    #base case 1:tree doesnt include node
    if (is_leaf(t))&(label(t)!=x):
        return []
    for b in branches(t):
        path = ([]+path).append(label(b))
        if label(b)==x:
            return path
        
#disc05 1.height
def height(t,h=0):
    #base case
    if is_leaf(t):
        #到达最底部，可能是height case1 -height从0计
        return h
    else:
        return max([height(b,h+1) for b in branches(t)])
#disc05 2.max sum
def max_path_sum(t):
    #base case
    if is_leaf(t):
        return label(t)
    #recursive case
    else:
        return max([label(t)+max_path_sum(b) for b in branches(t)])
#disc05 3.square new tree
def square_tree(t):
    #base case
    if is_leaf(t):
        return tree(pow(label(t),2))
    else:
        rest=[square_tree(b) for b in branches(t)]
        return tree(pow(label(t),2),rest)
#disc05 4.find path
def find_path(t,x):
    #base case(之前的base case选的label(t)==x 导致如果这个路径上没有x node的话，path因为触碰不到base case，在耗尽这条brance的所有node后使path为空。因此下面path加法会出问题) 
    if is_leaf(t):
        return [label(t)]
    #else:
    #    path=[label(t)]+[find_path(b,x) for b in branches(t)]
    #    if 
    #for 相比于list comprehension更注重即使地处理，不需要最后总结地时候总结某些信息
    for b in branches(t):
        path=[label(t)]+find_path(b,x)
        if x in path:
            return path



      
        
 
# Tree ADT

def tree(label, branches=[]):
    """Construct a tree with the given label value and a list of branches."""
    if change_abstraction.changed:
        for branch in branches:
            assert is_tree(branch), 'branches must be trees'
        return {'label': label, 'branches': list(branches)}
    else:
        for branch in branches:
            assert is_tree(branch), 'branches must be trees'
        return [label] + list(branches)

def label(tree):
    """Return the label value of a tree."""
    if change_abstraction.changed:
        return tree['label']
    else:
        return tree[0]

def branches(tree):
    """Return the list of branches of the given tree."""
    if change_abstraction.changed:
        return tree['branches']
    else:
        return tree[1:]

def is_tree(tree):
    """Returns True if the given tree is a tree, and False otherwise."""
    if change_abstraction.changed:
        if type(tree) != dict or len(tree) != 2:
            return False
        for branch in branches(tree):
            if not is_tree(branch):
                return False
        return True
    else:
        if type(tree) != list or len(tree) < 1:
            return False
        for branch in branches(tree):
            if not is_tree(branch):
                return False
        return True

def is_leaf(tree):
    """Returns True if the given tree's list of branches is empty, and False
    otherwise.
    """
    return not branches(tree)

def change_abstraction(change):
    change_abstraction.changed = change

change_abstraction.changed = False


def print_tree(t, indent=0):
    """Print a representation of this tree in which each node is
    indented by two spaces times its depth from the root.

    >>> print_tree(tree(1))
    1
    >>> print_tree(tree(1, [tree(2)]))
    1
      2
    >>> numbers = tree(1, [tree(2), tree(3, [tree(4), tree(5)]), tree(6, [tree(7)])])
    >>> print_tree(numbers)
    1
      2
      3
        4
        5
      6
        7
    """
    print('  ' * indent + str(label(t)))
    for b in branches(t):
        print_tree(b, indent + 1)

def copy_tree(t):
    """Returns a copy of t. Only for testing purposes.

    >>> t = tree(5)
    >>> copy = copy_tree(t)
    >>> t = tree(6)
    >>> print_tree(copy)
    5
    """
    return tree(label(t), [copy_tree(b) for b in branches(t)])

t = tree(3, [tree(5, [tree(1)]), tree(2)])
numbers = tree(1,[tree(2,[tree(3), tree(4)]), tree(5,[tree(6,[tree(7)]),tree(8)])])
t = tree(2, [tree(7, [tree(3), tree(6, [tree(5), tree(11)])] ), tree(15)])
tree2=tree(3,[tree(5,[tree(1)]),tree(2)]) 
height(tree2)
tree3 = tree(1, [tree(5, [tree(1), tree(3)]), tree(10)])
numbers = tree(1,
 [tree(2,
 [tree(3),
 tree(4)]),
 tree(5,
 [tree(6,
 [tree(7)]),
tree(8)])])
find_path(t,5)