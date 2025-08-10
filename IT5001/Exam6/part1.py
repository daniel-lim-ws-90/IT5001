def fizz_i(factor,n):
    numberList = []
    for i in range(n):
        if((i+1)%factor == 0):
            numberList.append('Fizz')
        else:
            numberList.append(i+1)
                              
    
    return numberList
    
def fizz_r(factor,n):
    if(n == 0):
        return []
    else:
        if(n%factor == 0):
            return  fizz_r(factor,n-1)+['Fizz']
        else:
            return  fizz_r(factor,n-1)+[n]
            
    
fizz_l = lambda factor,n:  None
    
def fizzbuzz(factor1,factor2,n):
    numberList = []
    for i in range(n):
        if((i+1)%factor1 == 0 and (i+1)%factor2 != 0):
            numberList.append('Fizz')
        elif((i+1)%factor1 != 0 and (i+1)%factor2 == 0):
            numberList.append('Buzz')
        elif((i+1)%factor1 == 0 and (i+1)%factor2 == 0):
            numberList.append('FizzBuzz')
        else:
            numberList.append(i+1)
                              
    
    return numberList
    

    

