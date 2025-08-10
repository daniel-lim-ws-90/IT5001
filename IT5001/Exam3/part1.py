# cannot use list comprehension
'''
cannot use the followings:
encode(), decode(), replace(), partition(), rpartition(),
split(), rsplit(), translate(), map(), count(),
find(), join(), rfind(), rsplit(), rstrip(), strip(),
sort(), sorted(), pop()
'''

def digitProductI(n):

    product = 1
    number = str(n)
    
    for i in range(len(number)):
        
        if(number[i] != '0'):
            product *= int(number[i])
         
    return product

def digitProductR(n):

    number = str(n)

    if(len(number)==1):
        
        if(number[0]=='0'):
            return 1
        else:
            return int(number[0])

    else:

         if(number[0]=='0'):
            return 1*digitProductR(int(number[1:]))
         else:
            return int(number[0])*digitProductR(int(number[1:]))

print(digitProductI(808)) # ans = 64
print(digitProductI(20))  # ans = 2
print(digitProductR(808)) # ans = 64
print(digitProductR(20))  # ans = 2


def finalDPI(n):
    
    newN = n

    while(newN > 9):

       newN = digitProductI(newN)
    
    
    return newN

def finalDPR(n):

    if(n < 10):
        return n
    else:
        return finalDPR(digitProductR(n))

print(finalDPI(19**5000)) # ans = 8
print(finalDPR(17**600))  # ans = 6
