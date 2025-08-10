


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

def nthAuspiciousNumNaive(n):

    return nthAuspiciousNum(n)


# Please comment or delete your test cases before submission

from time import time
for i in [1,2,3,4,5,10,20,50,100]:

    print(f'n={i}')
    st = time()
    print(nthAuspiciousNum(i),f'Time: {time()-st}s')
    st = time()
    print(nthAuspiciousNumNaive(i),f'Time: {time()-st}s')

