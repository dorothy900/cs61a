def product(m,n):
    #m,n:positive integer
    if n==1:
        return m
    else:
        return product(m,n-1)+m
result=product(5,3)
print(result)

def hailstone(n):
    if n==1:
        print(n)
        #step num:
        return 1
    else:
        print(n)
        if n%2==0:
            #state1: n is even
            #step num+1           
            return hailstone(n/2)+1
        else:
            #n is odd
            return hailstone(3*n+1)+1
step=hailstone(10)
print(step)
#DISCUTION 03-4
def find_smallest(n):
    record=9
    digit=0
    now_digit=0
    while n>0:
        n,last_digit=n//10,n%10
        if last_digit<record:
            #new smallest
            record=last_digit
            now_digit=digit+1
        digit+=1
    #return smallest num and its digit
    return record,now_digit
#find_smallest或许可以用Recursion

def countDigits(n):
    #count how mant digits 'n' has
    count=0
    while n>0:
        n=n//10
        count+=1
    return count

def merge(n1,n2):
    #Base case
    if n1==0:
        return n2
    elif n2==0:
        return n1
    #Recursive case,使n1,n2逐渐decrease
    else:
        smallest=9
        n1_smallestDigit,n1_digit=find_smallest(n1)
        n2_smallestDigit,n2_digit=find_smallest(n2)
        if n1_smallestDigit-n2_smallestDigit>0:
           smallest=n2_smallestDigit
           n2=n2-smallest*pow(10,n2_digit-1)              
        else:
           smallest=n1_smallestDigit
           n1=n1-smallest*pow(10,n1_digit-1)
        
         #如果smallest=0...上面的处理会失效
         #n1,n2后续处理
        n1_smallestDigit,n1_digit=find_smallest(n1)
        n2_smallestDigit,n2_digit=find_smallest(n2)
        if (n2_smallestDigit==0):
               if n2_digit==1:
                   #0正好在末位
                   n2=n2//10
               else:
                   #0 位于其他位置
                   before,after=n2//pow(10,n2_digit),n2%pow(10,n2_digit)
                   mutipler=countDigits(after)
                   n2=before*mutipler+after
        if (n1_smallestDigit==0):
               if n1_digit==1:
                   #0正好在末位
                   n1=n1//10
               else:
                   #0 位于其他位置
                   before,after=n1//pow(10,n1_digit),n1%pow(10,n1_digit)
                   mutipler=countDigits(after)
                   n2=before*mutipler+after
        return merge(n1,n2)*10+smallest
print(merge(12,41))
        
def make_func_repeater(f,x):
    def repeat(times):
        if times==1:
            #base case
            return f(x)
        else:
            #recursive case f(f(x))---f(repeatTimes-1)
            return f(make_func_repeater(f,x)(times-1))
    return repeat
incr_1=make_func_repeater(lambda x:x+1,1)
print(incr_1(2))
print(incr_1(5))

#1.6 iteration->Recursion
#keep track of k(1->n)
#recursive寻找较小的数是否是它的factor,
def is_prime(n):
     if n==1:
        #base case,1 is not prime num
        return False

def prime_helper(n,k):
    #count factor
    if k==1:
        return 1
    else:        
        return prime_helper(n,k-1)+1




