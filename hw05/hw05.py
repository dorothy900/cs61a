class VendingMachine:
    """A vending machine that vends some product for some price.

    >>> v = VendingMachine('candy', 10)
    >>> v.vend()
    'Inventory empty. Restocking required.'
    >>> v.add_funds(15)
    'Inventory empty. Restocking required. Here is your $15.'
    >>> v.restock(2)
    'Current candy stock: 2'
    >>> v.vend()
    'You must add $10 more funds.'
    >>> v.add_funds(7)
    'Current balance: $7'
    >>> v.vend()
    'You must add $3 more funds.'
    >>> v.add_funds(5)
    'Current balance: $12'
    >>> v.vend()
    'Here is your candy and $2 change.'
    >>> v.add_funds(10)
    'Current balance: $10'
    >>> v.vend()
    'Here is your candy.'
    >>> v.add_funds(15)
    'Inventory empty. Restocking required. Here is your $15.'

    >>> w = VendingMachine('soda', 2)
    >>> w.restock(3)
    'Current soda stock: 3'
    >>> w.restock(3)
    'Current soda stock: 6'
    >>> w.add_funds(2)
    'Current balance: $2'
    >>> w.vend()
    'Here is your soda.'
    """
    "*** YOUR CODE HERE ***"
    def __init__(self,product,price):
        self.product=product
        self.price=price
        self.inventory=0
        self.balance=0
    def vend(self):
        if self.inventory==0:
            return 'Inventory empty. Restocking required.'
        if self.balance<self.price:
            return 'You must add ${0} more funds.'.format(self.price-self.balance)
        elif self.balance>self.price:
            self.inventory-=1
            diff=self.balance-self.price
            self.balance=0
            return 'Here is your {0} and ${1} change.'.format(self.product,diff)
        else:
            self.inventory-=1
            self.balance=0
            return 'Here is your {0}.'.format(self.product)
    
    def add_funds(self,funds):
        if self.inventory==0:
            return 'Inventory empty. Restocking required. Here is your ${0}.'.format(funds)
        else:
            self.balance+=funds
            return 'Current balance: ${0}'.format(self.balance)

    def restock(self,amount):
        self.inventory+=amount
        return 'Current {0} stock: {1}'.format(self.product,self.inventory)





class Mint:
    """A mint creates coins by stamping on years.
    The update method sets the mint's stamp to Mint.current_year.

    >>> mint = Mint()
    >>> mint.year
    2020
    >>> dime = mint.create(Dime)
    >>> dime.year
    2020
    >>> Mint.current_year = 2100  # Time passes
    >>> nickel = mint.create(Nickel)
    >>> nickel.year     # The mint has not updated its stamp yet
    2020
    >>> nickel.worth()  # 5 cents + (80 - 50 years)
    35
    >>> mint.update()   # The mint's year is updated to 2100
    >>> Mint.current_year = 2175     # More time passes
    >>> mint.create(Dime).worth()    # 10 cents + (75 - 50 years)
    35
    >>> Mint().create(Dime).worth()  # A new mint has the current year
    10
    >>> dime.worth()     # 10 cents + (155 - 50 years)
    115
    >>> Dime.cents = 20  # Upgrade all dimes!
    >>> dime.worth()     # 20 cents + (155 - 50 years)
    125
    """
    current_year = 2020

    def __init__(self):
        self.update()

    def create(self, kind):
        "*** YOUR CODE HERE ***"
        if isinstance(kind(2020),Dime):
            dime=Dime(self.year)
            dime.cents=Dime.cents
            return dime
        if isinstance(kind(2020),Nickel):
            nickel=Nickel(self.year)
            nickel.cents=Nickel.cents
            return nickel
        

    def update(self):
        "*** YOUR CODE HERE ***"
        self.year=Mint.current_year

class Coin:
    def __init__(self, year):
        self.year = year

    def worth(self):
        "*** YOUR CODE HERE ***"
        if isinstance(self,Dime):
            self.cents=Dime.cents
        if isinstance(self,Nickel):
            self.cents=Nickel.cents
        diff=Mint.current_year-self.year-50
        if diff>0:
            return self.cents+diff
        else:
            return self.cents
       

class Nickel(Coin):
    cents = 5

class Dime(Coin):
    cents = 10




def store_digits(n):
    """Stores the digits of a positive number n in a linked list.

    >>> s = store_digits(1)
    >>> s
    Link(1)
    >>> store_digits(2345)
    Link(2, Link(3, Link(4, Link(5))))
    >>> store_digits(876)
    Link(8, Link(7, Link(6)))
    >>> # a check for restricted functions
    >>> import inspect, re
    >>> cleaned = re.sub(r"#.*\\n", '', re.sub(r'"{3}[\s\S]*?"{3}', '', inspect.getsource(store_digits)))
    >>> print("Do not use str or reversed!") if any([r in cleaned for r in ["str", "reversed"]]) else None
    """
    "*** YOUR CODE HERE ***"
    #iteration(successful)
#    pre=Link(n%10,Link.empty)
#    while n//10:
#        #23
#        rest=pre
#        pre=Link((n//10)%10,rest)
#        n//=10
#    return pre

    #recursion(successful)
    #base case
    if n//10==0:
        return Link(n)
    #recursive case
    pre=store_digits(n//10)
    #寻找合适的位置（empty list）改成curr list
    #然而linked list无法mutation,所以用exec去赋值
    empty_part=pre.rest
    command='pre.rest'
    while empty_part!=Link.empty:
        empty_part=empty_part.rest
        command+='.rest'
    command+='= Link(n%10)'
    #rest is Link.empty
    exec(command)
    return pre



def is_bst(t):
    """Returns True if the Tree t has the structure of a valid BST.

    >>> t1 = Tree(6, [Tree(2, [Tree(1), Tree(4)]), Tree(7, [Tree(7), Tree(8)])])
    >>> is_bst(t1)
    True
    >>> t2 = Tree(8, [Tree(2, [Tree(9), Tree(1)]), Tree(3, [Tree(6)]), Tree(5)])
    >>> is_bst(t2)
    False
    >>> t3 = Tree(6, [Tree(2, [Tree(4), Tree(1)]), Tree(7, [Tree(7), Tree(8)])])
    >>> is_bst(t3)
    False
    >>> t4 = Tree(1, [Tree(2, [Tree(3, [Tree(4)])])])
    >>> is_bst(t4)
    True
    >>> t5 = Tree(1, [Tree(0, [Tree(-1, [Tree(-2)])])])
    >>> is_bst(t5)
    True
    >>> t6 = Tree(1, [Tree(4, [Tree(2, [Tree(3)])])])
    >>> is_bst(t6)
    True
    >>> t7 = Tree(2, [Tree(1, [Tree(5)]), Tree(4)])
    >>> is_bst(t7)
    False
    """
    "*** YOUR CODE HERE ***"
    def bst_min(t):
        #return min label
        #base case
        if t.is_leaf():
            return t.label
        #recursive case
        else:
            return min(t.label,min([bst_min(b) for b in t.branches]))
            

    def bst_max(t):
        if t.is_leaf():
            return t.label
        #recursive case
        else:
            return max(t.label,max([bst_max(b) for b in t.branches]))
    def is_bst_Helper(t,res):
         #base case
        if t.is_leaf():
            #leaf
            return True
        else:
        #左边的max要比label小
        #右边的min要比label大
        #at most 2 branches
            ans=True
            if len(t.branches)==2:
                if t.label>=bst_max(t.branches[0]) and t.label<=bst_min(t.branches[1]):
                    ans= True
                else:
                    ans=False                
            elif len(t.branches)==1:
            #视作左还是右？
                if t.label>=bst_max(t.branches[0]) or t.label<=bst_min(t.branches[0]):
                    ans= True   
                else:
                    ans=False                 
            else:
            #超过2个branches或者大小不满足
                ans=False
            res.append(ans)
            for b in t.branches:
                res.append(is_bst_Helper(b,res))    
            if False in res:
                return False
            else:
                return True
    return is_bst_Helper(t,[])

def preorder(t):
    """Return a list of the entries in this tree in the order that they
    would be visited by a preorder traversal (see problem description).

    >>> numbers = Tree(1, [Tree(2), Tree(3, [Tree(4), Tree(5)]), Tree(6, [Tree(7)])])
    >>> preorder(numbers)
    [1, 2, 3, 4, 5, 6, 7]
    >>> preorder(Tree(2, [Tree(4, [Tree(6)])]))
    [2, 4, 6]
    """
    "*** YOUR CODE HERE ***"
    def preorder_Helper(t,res):
        #base case
        if t.is_leaf():
            return [t.label]
        #recursive case
        else:
            res.append(t.label)
            for b in t.branches:  
                #之前总是失败，因为我调用的preorder_helper(b,[res])
                # 实际上此处有些iteration的概念,res代表old list,preorder的结果代表根据branch新产生的preorder_list   
                # 按之前的写法，产生的结果会不断累计上一些不必要的值           
                res=res+preorder_Helper(b,[])
        return res
    return preorder_Helper(t,[])        


def path_yielder(t, value):
    """Yields all possible paths from the root of t to a node with the label value
    as a list.

    >>> t1 = Tree(1, [Tree(2, [Tree(3), Tree(4, [Tree(6)]), Tree(5)]), Tree(5)])
    >>> print(t1)
    1
      2
        3
        4
          6
        5
      5
    >>> next(path_yielder(t1, 6))
    [1, 2, 4, 6]
    >>> path_to_5 = path_yielder(t1, 5)
    >>> sorted(list(path_to_5))
    [[1, 2, 5], [1, 5]]

    >>> t2 = Tree(0, [Tree(2, [t1])])
    >>> print(t2)
    0
      2
        1
          2
            3
            4
              6
            5
          5
    >>> path_to_2 = path_yielder(t2, 2)
    >>> sorted(list(path_to_2))
    [[0, 2], [0, 2, 1, 2]]
    """

    "*** YOUR CODE HERE ***"
    #recursive case:也许我们得让recursive发生的条件广泛一点
    if t:
        for b in t.branches:
            #rest_path:list from generator
            for rest_path in path_yielder(b,value):
                #之前我写的extend,但是extend返回值是NoneType！！！
                yield [t.label]+(rest_path)
    #base case
    if t.label==value:
        yield [t.label]  


           

class Link:
    """A linked list.

    >>> s = Link(1)
    >>> s.first
    1
    >>> s.rest is Link.empty
    True
    >>> s = Link(2, Link(3, Link(4)))
    >>> s.first = 5
    >>> s.rest.first = 6
    >>> s.rest.rest = Link.empty
    >>> s                                    # Displays the contents of repr(s)
    Link(5, Link(6))
    >>> s.rest = Link(7, Link(Link(8, Link(9))))
    >>> s
    Link(5, Link(7, Link(Link(8, Link(9)))))
    >>> print(s)                             # Prints str(s)
    <5 7 <8 9>>
    """
    empty = ()

    def __init__(self, first, rest=empty):
        assert rest is Link.empty or isinstance(rest, Link)
        self.first = first
        self.rest = rest

    def __repr__(self):
        if self.rest is not Link.empty:
            rest_repr = ', ' + repr(self.rest)
        else:
            rest_repr = ''
        return 'Link(' + repr(self.first) + rest_repr + ')'

    def __str__(self):
        string = '<'
        while self.rest is not Link.empty:
            string += str(self.first) + ' '
            self = self.rest
        return string + str(self.first) + '>'


class Tree:
    """
    >>> t = Tree(3, [Tree(2, [Tree(5)]), Tree(4)])
    >>> t.label
    3
    >>> t.branches[0].label
    2
    >>> t.branches[1].is_leaf()
    True
    """
    def __init__(self, label, branches=[]):
        for b in branches:
            assert isinstance(b, Tree)
        self.label = label
        self.branches = list(branches)

    def is_leaf(self):
        return not self.branches

    def map(self, fn):
        """
        Apply a function `fn` to each node in the tree and mutate the tree.

        >>> t1 = Tree(1)
        >>> t1.map(lambda x: x + 2)
        >>> t1.map(lambda x : x * 4)
        >>> t1.label
        12
        >>> t2 = Tree(3, [Tree(2, [Tree(5)]), Tree(4)])
        >>> t2.map(lambda x: x * x)
        >>> t2
        Tree(9, [Tree(4, [Tree(25)]), Tree(16)])
        """
        self.label = fn(self.label)
        for b in self.branches:
            b.map(fn)

    def __contains__(self, e):
        """
        Determine whether an element exists in the tree.

        >>> t1 = Tree(1)
        >>> 1 in t1
        True
        >>> 8 in t1
        False
        >>> t2 = Tree(3, [Tree(2, [Tree(5)]), Tree(4)])
        >>> 6 in t2
        False
        >>> 5 in t2
        True
        """
        if self.label == e:
            return True
        for b in self.branches:
            if e in b:
                return True
        return False

    def __repr__(self):
        if self.branches:
            branch_str = ', ' + repr(self.branches)
        else:
            branch_str = ''
        return 'Tree({0}{1})'.format(self.label, branch_str)

    def __str__(self):
        def print_tree(t, indent=0):
            tree_str = '  ' * indent + str(t.label) + "\n"
            for b in t.branches:
                tree_str += print_tree(b, indent + 1)
            return tree_str
        return print_tree(self).rstrip()
    

    


