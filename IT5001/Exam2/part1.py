# cannot use list comprehension
'''
cannot use the followings:
encode(), decode(), replace(), partition(), rpartition(),
split(), rsplit(), translate(), map(), count(),
find(), join(), rfind(), rsplit(), rstrip(), strip(),
sort(), sorted(), pop()
'''
# Please comment or delete your test cases before submission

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

#please comment out or delete these test cases before submission

print(goodMatchI(m1,f1))
print(goodMatchR(m1,f1))


def rotateArrayLessMemory(array):

    
       x = array[-1]
       array.insert(0,x)
       del array[-1]
    
        
      

def countGoodMatches(array1, array2):
    
    count = 0
    for i in range(len(array1)):
        if (array1[i] == array2[i]):
            count += 1
    
    return count



def maxRotationalGoodMatch(maleCL, femaleCL):
    
    CopyMale = maleCL[:]
    
    count = countGoodMatches(CopyMale,femaleCL)
    
    for i in range(len(femaleCL)):

        rotateArrayLessMemory(CopyMale)
        
        x = countGoodMatches(CopyMale,femaleCL)
        
        if(count < x ):
            count = x
        else:
            break
        
    
    return count

#please comment out or delete these test cases before submission
print(maxRotationalGoodMatch(m1,f1))



