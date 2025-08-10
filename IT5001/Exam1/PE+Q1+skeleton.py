
from pprint import pprint

print("Part 1")

def alpha2num(s):
    
    value = ord(s)
    
    if(value > 96 and value < 123):
        return value - 96
    
    elif(value > 64 and value < 91):
        return value - 64
        
    else:
        return 0

#Test cases
print(alpha2num('a'))
print(alpha2num('C'))
print(alpha2num('R'))

def strValueI(s):
    
    count = 0
    for i in s:
        count += alpha2num(i)
    return count

#Test cases
print(strValueI("practical"))
print(strValueI("is"))
print(strValueI("easy"))

def strValueR(s):
    
    if(len(s) == 1):
        return alpha2num(s[0])
    else:
        return alpha2num(s[0]) + strValueR(s[1:])

#Test cases
print(strValueR("practical"))
print(strValueR("is"))
print(strValueR("easy"))
