from random import *

def nChooseK(n,k):

    i = 0
    j = 0
    x = 1

    if(k>n):
        return

    while(i+j<2*(n-k)):

        if(x%(i+1)==0 and i < (n-k)):

            x = x//(i+1)
            i+=1
            
        else:

            x = x*(n-j)
            j+=1

    return x
            

  


def nChooseK1(n,k):

    x = 1

    if(k > n ):
        return
    
    for i in range(n-k):

        
            x *= (n-i)/(i+1)


    return int(x)




def nChooseK2(n,k):

    x = 1
    flag = 1;

    if(k > n ):
        return
    
    for i in range(n-k):

           

            if(x%(i+1)==0 and flag == 1):

                flag = 1;
                x *= (n-i)
                x /= (i+1)

            elif(x%(i+1)!=0 and flag == 1):
                
                x *= (n-i)
                flag = 0
                
            else:
                x *= (n-i)
                x /= (i+1)
                x /= (i)
                


    return x
        
        
                

    


def nChooseK_recursive(n,k):

    if(k == 0):
        return 1
    elif(k == n):
        return 1
    else:
        return nChooseK_recursive(n-1,k-1) + nChooseK_recursive(n-1,k)




    
def monte_carlo_pi(n):

    inCircle = 0
    outCircle = 0

    for i in range(n):

        p_1 = random()
        p_2 = random()
        
        if(p_1*p_1 + p_2*p_2 <= 1):

            inCircle += 1
            
        else:

            outCircle += 1
        
    
    
    return 4*(inCircle)/((outCircle)+(inCircle)) # write your code here


def sumArray_recursive(list):

    if(len(list)==1):
        return list[0]
    else:
        return list[0] + sumArray_recursive(list[1::])

def sum(string):

    x=0

    for i in string:
        
        x += int(i)

    return str(x)


def finalSum(string):

    x = string
    
    while(len(x) > 1):
        x = sum(x)

    return x


def finalSum_recursive(string):

    if(len(string)==1):
        return string
    else:
        newString = sum(string)
        return finalSum_recursive(newString)

def factorial_recursive(n):

    if(n==1):
        return 1
    else:
        return n*factorial_recursive(n-1)

def euler_recursive(x,n):

    if(n ==0):
        return 1
    else:
        return euler_recursive(x,n-1)+ (x**n)/(factorial_recursive(n))

    

def euler(x,n):

    result = 0
    y = 1
    z = 1
    
    for i in range(n):

        y = (i+1)*y 
        z = x*z
        
        result = result +(z/y)
    
    return result    


print(euler(7,20))
        
