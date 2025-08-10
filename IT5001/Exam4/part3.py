''''

def helper(x,y,z):

    result = ""

    for i in range(len(x)):
                

        if(x[i] == 'B'):

            result = result+z

        else:

            result = result+y

    return result


def fib2(n, a = 'F', b='B', c = helper(a+b,a,b)):

    if n == 1:
        
        return c
    
    if n == 2:
        
        return c

    if(n%2 == 1):


        return (n//2 + 1, b, a+b,   
       

    else:

       
'''    
    



fibans3 = {}

def fib(n, a = 'F', b = 'B'):

    
    if n == 1:
        return a
    
    if n == 2:
        return b


    return fib(n - 1, b, a+b)


def nth_day_pw(n):
    return fib(n)


def nth_day_pw_I(n): 

    x_1 = ['B']
    x_2 = ['F']  

    for i in range(n-2):

        temp = x_1[:]
        x_1 =  x_2 + x_1 
        x_2 = temp

    return ''.join(x_1)


fibans2 = {}

def nth_day_pw_R1(n):

    if n in fibans2.keys():

        return fibans2[n]

    if(n==1):
        return 'F'
    elif(n==2):
        return 'B'
    else:
        ans = nth_day_pw_R1(n-2) + nth_day_pw_R1(n-1)
        fibans2[n] = ans
        return ans


fibans1 = {}    

def nth_day_pw_R2(n):
    

    if n in fibans1.keys():

        return fibans1[n]
    
    
    if(n==1):
        
        fibans1[1] = 'F'
        return 'F'
    
    if(n==2):
        
        fibans1[2] = 'B'
        return 'B'
    

    result = ""

    y=""
    z=""
    x=""



    if(n%2 == 1):

            
        y = nth_day_pw_R2((n-1)//2)
        z = nth_day_pw_R2((n+1)//2)

        fibans1[(n-1)//2] = y
        fibans1[(n+1)//2] = z
        
        x = y+z

    else:

        y = nth_day_pw_R2(n//2)
        z = nth_day_pw_R2((n//2)+1)

        fibans1[(n)//2] = y
        fibans1[(n//2)+1] = z
        
        x = z

            

    for i in range(len(x)):
                

        if(x[i] == 'B'):

            result = result+z

        else:

            result = result+y

    
    fibans1[n] = result
    
    return result
   

            
          
'''
for i in range(1,11):
    print(nth_day_pw(i))

print(len(nth_day_pw_R1(20)))

print(len(nth_day_pw_R2(31)))

print(len(nth_day_pw(41)))
'''
#print(len(nth_day_pw_R1(31)))
#print(len(nth_day_pw_R2(31)))
print(len(nth_day_pw(40)))

def kth_letter_nth_day_pw_R(k,n):
    

    x = nth_day_pw_R(n-2)

    if(k < len(x)):

        return x[k-1]

    else:

        y = nth_day_pw_R(n-1)

        return y[k-len(x)-1]

    

def kth_letter_nth_day_pw(k,n):

    
    x = ''
    i = n%2
    y = x

    while (k > len(x)):

        i+=2
        x = nth_day_pw(i)
        

    return x[k-1]
    



#print(kth_letter_nth_day_pw(2,6))
#print(kth_letter_nth_day_pw(3,8))
print(kth_letter_nth_day_pw(123456789,99999))
print(kth_letter_nth_day_pw(123456789,9875))


