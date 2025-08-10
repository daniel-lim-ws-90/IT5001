from time import time
import math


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



def createFilledMatrix(r,c,char):
    return [[char]*c]*r


# this function is given
# no need to copy to coursemology
def mTightPrint(m):
    for r in m:
        print(''.join(r))

# Two example "pictures"
pic0 = [['.', '.', '.', '.', '.', '.', '.', '.', '.', '.', '.', '.'], ['.', '.', '.', '.', '.', '.', '.', '.', '.', '.', '.', '.'], ['.', '.', '.', '.', '.', '.', '#', '.', '.', '.', '.', '.'], ['.', '.', '.', '.', '.', '#', '#', '#', '.', '.', '.', '.'], ['.', '.', '.', '.', '.', '.', '#', '.', '.', '.', '.', '.'], ['.', '.', '.', '.', '.', '.', '.', '.', '.', '.', '.', '.'], ['.', '.', '.', '.', '.', '.', '.', '.', '.', '.', '.', '.']]
pic = [['.', '.', '.', '.', '.', '.', '.', '.', '.', '.', '.', '.'], ['.', '.', '.', '.', '.', '.', '.', '.', '.', '.', '.', '.'], ['.', '.', '.', '.', '.', '.', '#', '.', '.', '.', '.', '.'], ['.', '.', '.', '.', '.', '.', '#', '.', '.', '.', '.', '.'], ['.', '.', '.', '#', '#', '#', '#', '#', '#', '#', '.', '.'], ['.', '.', '.', '.', '.', '.', '#', '.', '.', '.', '.', '.'], ['.', '.', '.', '.', '.', '.', '#', '.', '.', '.', '.', '.'], ['.', '.', '.', '.', '.', '.', '#', '.', '.', '.', '.', '.'], ['.', '.', '.', '.', '.', '#', '.', '#', '.', '.', '.', '.'], ['.', '.', '.', '.', '#', '.', '.', '.', '#', '.', '.', '.'], ['.', '.', '.', '#', '.', '.', '.', '.', '.', '#', '.', '.'], ['.', '.', '.', '.', '.', '.', '.', '.', '.', '.', '.', '.'], ['.', '.', '.', '.', '.', '.', '.', '.', '.', '.', '.', '.']]
    



def thickening(realpic):

    #create deep copy

    pic = [row[:] for row in realpic]

    for x in range(1,len(pic)-1):
        
        for y in range(1,len(pic[x])-1):
            if (pic[x][y] == '#'):

                for i in range(-1,2):
                    for j in range(-1,2):

                        if(pic[x+i][y+j] == '.'):
                            pic[x+i][y+j] = '?'
                 
                        
    for x in pic:
        
        for y in range(len(x)):
            
            if(x[y] == '?'):
                
               x[y] = '#'
                                            
 
    return pic




def thinning(realpic):

    #create deep copy

    pic = [row[:] for row in realpic]
    

    for x in range(1,len(pic)-1):
        for y in range(1,len(pic[x])-1):
            if (pic[x][y] == '#'):
                count = 0
                for i in range(-1,2):
                    for j in range(-1,2):

                        if((pic[x+i][y+j] == '#' or pic[x+i][y+j] == '?')):
                            count += 1

                if(count==9):
                        pic[x][y] = '?'
                 
                        
    for x in pic:
        for y in range(len(x)):
            
            if(x[y] == '?'):
                
                x[y] = '#'
               
            else:

                x[y] = '.'

                
 
    return pic





anspic = [['.', '.', '.', '.', '.', '.', '.', '.', '.', '.', '.', '.'], ['.', '.', '.', '.', '.', '#', '#', '#', '.', '.', '.', '.'], ['.', '.', '.', '.', '.', '#', '#', '#', '.', '.', '.', '.'], ['.', '.', '#', '#', '#', '#', '#', '#', '#', '#', '#', '.'], ['.', '.', '#', '#', '#', '#', '#', '#', '#', '#', '#', '.'], ['.', '.', '#', '#', '#', '#', '#', '#', '#', '#', '#', '.'], ['.', '.', '.', '.', '.', '#', '#', '#', '.', '.', '.', '.'], ['.', '.', '.', '.', '#', '#', '#', '#', '#', '.', '.', '.'], ['.', '.', '.', '#', '#', '#', '#', '#', '#', '#', '.', '.'], ['.', '.', '#', '#', '#', '#', '#', '#', '#', '#', '#', '.'], ['.', '.', '#', '#', '#', '#', '.', '#', '#', '#', '#', '.'], ['.', '.', '#', '#', '#', '.', '.', '.', '#', '#', '#', '.'], ['.', '.', '.', '.', '.', '.', '.', '.', '.', '.', '.', '.']]


#tpic = thickening(pic1)


mTightPrint(pic)
print(' ')
print(' ')
print(' ')
tpic = thickening(pic)
mTightPrint(tpic)
print(tpic == anspic)
print(' ')
print(' ')
print(' ')
ttpic = thickening(tpic)
mTightPrint(ttpic)
print(' ')
print(' ')
print(' ')
pic2 = thinning(ttpic)
mTightPrint(tpic)
#mTightPrint(ttpic)
print(' ')
print(' ')
print(' ')
pic2 = thinning(ttpic)
mTightPrint(pic2)


def LCM_2(x,y):

    if(y > x):

        k = y

        while(k%x != 0):

            k+=y

        return k
    
    else:

        k = x

        while(k%y != 0):

            k+=x

        return k
        
'''
def LCM(array):

    if(len(array)==2):

        return LCM_2(array[0],array[1])
    
    else:

        return LCM_2(array[0], LCM(array[1:]))
'''

    
'''
def LCM(array):

    sort_array = sorted(array)

    start = sort_array[0]

    lcm = start

    for i in range(len(array)):

        while(lcm % array[i] != 0):

            lcm += start

        start = lcm

    return lcm
'''



def LCM_S(array):

    sort_array = sorted(array)
    #no need sort

    #sort_array = array.copy()

    lcm = sort_array[0]

    for i in range(0,len(array)):

        gcd = math.gcd(lcm,array[i])
        #O(log n)
        lcm = lcm*array[i]//gcd


    return lcm


'''

def LCM(array):

    


    if(len(array)==2):

        return array[0]*array[1]//(math.gcd(array[0],array[1]))
    
    else:

        #newArray = []

        if(len(array)%2 == 0):

            #return LCM([x*y//(math.gcd(x,y)) for (x, y) in zip(array[1:len(array):2], array[::2])])

            
            for i in range(1,len(array),2):

                array[i] = (array[i]*array[i-1]//(math.gcd(array[i],array[i-1])))

            
            return LCM(array[1::2])
            

        else:


            

            array[1] = array[0]*array[1]//(math.gcd(array[0],array[1]))

            array.pop(0)

            #return LCM([x*y//(math.gcd(x,y)) for (x, y) in zip(array[1:len(array):2], array[::2])])
                   
            

            for i in range(1,len(array),2):

                array[i] = (array[i]*array[i-1]//(math.gcd(array[i],array[i-1])))

            
            return LCM(array[1::2])


'''
        
                            
def LCM(array1):

    array = array1[:]
    

    while(len(array)> 3):
        

        #newArray = []
       

        if(len(array)%2 == 0):

            
            for i in range(1,len(array),2):

                #newArray.append(array[i]*array[i-1]//(math.gcd(array[i],array[i-1])))
                array[i] = (array[i]*array[i-1]//(math.gcd(array[i],array[i-1])))

            #array.clear()
            array = array[1::2]
                       

        else:
 

            array[1] = array[0]*array[1]//(math.gcd(array[0],array[1]))

            array.pop(0)


            for i in range(1,len(array),2):

                #newArray.append(array[i]*array[i-1]//(math.gcd(array[i],array[i-1])))
                array[i] = (array[i]*array[i-1]//(math.gcd(array[i],array[i-1])))

            #array.clear()
            array = array[1::2]
            
                   

    return array[0]*array[1]//(math.gcd(array[0],array[1]))






print("Example:")
print(LCM([2,3,4,2]))
# ans = 12
print(LCM([399,772,163,959,242]))
# ans = 832307365428
print(LCM([2,3,7,11,19,23,29,4]))
# ans = 11709852





# Test code for the final part timing


for k in range(1,10):        
    longl = [i for i in range(3,25000*k+2,5)]
    st = time()
    lastTenDigits = LCM(longl)%(10**10)
    print(f'List size = {len(longl)}:Last 10 digits = {lastTenDigits}, time taken = {time()-st:.2f}s')


 


'''
### Results for you to reference

List size = 5000:Last 10 digits = 5784823808, time taken = 0.03s
List size = 10000:Last 10 digits = 4849531904, time taken = 0.08s
List size = 15000:Last 10 digits = 8952091648, time taken = 0.14s
List size = 20000:Last 10 digits = 1723308032, time taken = 0.22s
List size = 25000:Last 10 digits = 2434705408, time taken = 0.31s
List size = 30000:Last 10 digits = 2554353664, time taken = 0.41s
List size = 35000:Last 10 digits = 467366912, time taken = 0.52s
List size = 40000:Last 10 digits = 7877574656, time taken = 0.65s
List size = 45000:Last 10 digits = 8441117696, time taken = 0.78s
'''
    

                           

                       
                       
                           



    



                 




        
        



    
