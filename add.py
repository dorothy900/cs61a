class Link:
    empty=()
    def __init__(self,first,rest=empty):
        assert rest is Link.empty or isinstance(rest,Link)
        self.first=first
        self.rest=rest

def add(s,v):
    if s is Link.empty:
        return Link(v)
    else:
        if s.first>v:
            return Link(v,s)
        elif s.first==v:
            return s
        else:
            return Link(s.first,add(s.rest,v))
res=add(Link(1,Link(3,Link(5))),0)
print(res)

class Tree:
    def __init__(self,label,branches=[]):
        self.label=label
        for b in branches:
            assert isinstance(b,Tree)
        self.branches=list(branches)

def prune(t,n):
    if t.label==n:
        t.branches=[]
    #recursive case
    else:
        t.branches=[prune(b,n) for b in t.branches]
t=Tree(1,[Tree(3),Tree(4)])

#prune(tree,3)