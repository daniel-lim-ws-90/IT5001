def goodMatchI(fpp, mpp):
    
    resultList = ""
    
    for i in range(len(fpp)):

        
        if(fpp[i] == mpp[i]):
            resultList += "C"
        else:
            resultList += "X"
        
    
    return resultList


def goodMatchR(fpp, mpp):

    if(len(fpp) != len(mpp)):

        return
    
    if(len(fpp) == 1 and len(mpp) == 1):
        if(fpp[0] == mpp[0]):
            return 'C'
        else:
            return 'X'
    
    else:
         if(fpp[0] == mpp[0]):
            return 'C'+ goodMatchR(fpp[1:], mpp[1:])
         else:
            return 'X'+ goodMatchR(fpp[1:], mpp[1:])


        
f1 = ['INFP','INFP','ENTP','ENFJ','INFP','ENFJ']
m1 = ['INFP','INTP','ENFJ','ISFJ','INFP','INFP']

#print(goodMatchI(f1,m1))
#print(goodMatchR(f1,m1))

def rotateArray(array):

        y = array[-1]
        x = array[:-1]
        #print(x)
        #print([y]+x)
        return [y]+x

def rotateArrayLessMemory(array):

       x = array[-1]
       array.insert(0,x)
       del array[-1]
       #print(array)
        
      

def countGoodMatches(array1, array2):
    
    count = 0
    for i in range(len(array1)):
        if (array1[i] == array2[i]):
            count += 1
    
    return count
            
        
        
    
def maxRotationalGoodMatch(femaleCL, maleCL):
    
    CopyMale = maleCL[:]
    
    count = countGoodMatches(CopyMale,femaleCL)
    
    for i in range(len(femaleCL)):

        rotateArrayLessMemory(CopyMale)

        
        x = countGoodMatches(CopyMale,femaleCL)
        
        if(count < x ):
            count = x

        
    
    return count



def getMin(a,b):

    if(a < b):
        return a
    else:
        return b



def maxAnyCombGoodMatch(f1,m1):

    female_dict = {}
    male_dict = {}

    counter = 0

    for i in range(len(f1)):

        if(female_dict.get(f1[i]) == None):
            female_dict[f1[i]] = 1
        else:
            female_dict[f1[i]] += 1

    for i in range(len(m1)):

        if(male_dict.get(m1[i]) == None):
            male_dict[m1[i]] = 1
        else:
            male_dict[m1[i]] += 1

    for key, value in male_dict.items():

        #print(key)
        #print(value)

        if(female_dict.get(key) != None):
            #print(key)
            #print(value)
            counter += getMin(value, female_dict[key])

    return counter

        
def nthAuspiciousNum_wrong(n):

    if(n == 1):
        
       return '8'

    if(n ==2):

       return '9'

    
    i = 1
    x = n

    while (x > 2**(i)):
           
        x = x - 2**i
        i = i+1

    stringBinary = list(bin(x)[2:])

    for i in range(len(stringBinary)):

        if(stringBinary[i] == '0'):

            stringBinary[i]='8'
        else:
            stringBinary[i]='9'
            

    
                 

    return int(''.join(stringBinary))


def nthAuspiciousNum(n):

    if(n==1):

        return '8'

    if(n == 2):

        return '9'


    i = 1
    x = n

    while (x > 2**(i)):
           
        x = x - 2**i
        i = i+1


    x = x - 1
    

    stringBinary = str(bin(x)[2:])

    stringBinary = '0'*(i-len(stringBinary)) + stringBinary

    result = ''

    for i in range(len(stringBinary)):

        if(stringBinary[i] == '0'):

            result = result + '8'
            
        else:

            result = result + '9'

    return int(result)

    

    

   

    
    
#print(maxRotationalGoodMatch(f1, m1))
#print(maxAnyCombGoodMatch(f1,m1))
print(nthAuspiciousNum(10))
print(nthAuspiciousNum(59))
print(nthAuspiciousNum(100))

#print(nthAuspiciousNum(10**20))
#print(nthAuspiciousNum(10**20+2))
#print(len(str(nthAuspiciousNum(10**1000))))


