def compareDNA_I(dna1, dna2):

    result = ""
    for i in range(len(dna1)):
        if(dna1[i] == dna2[i]):
            result += '*'
        else:
            result += '.'

    return result

def compareDNA_R(dna1, dna2):

    if(len(dna1) == 1 and len(dna2) ==1):

        if(dna1[0] == dna2[0]):

            return '*'

        else:

            return '.'

    else:

        if(dna1[0] == dna2[0]):

            return '*' + compareDNA_R(dna1[1:], dna2[1:])

        else:

            return '.' + compareDNA_R(dna1[1:], dna2[1:])

        
#print(compareDNA_I('AGTCATATAC','ACTCATGTAA'))

#print(compareDNA_R('AGTCATATAC','ACTCATGTAA'))


def local_peak_array_version(array):

    if(len(array)==1):
        return 0
    elif(array[0] > array[1]):
        return 0
    elif(array[-1] > array[-2]):
        return len(array)-1
    else:
        for i in range(1,len(array)-1):
            if(array[i]> array[i-1] and array[i] > array[i+1]):
                return i


def local_peak_function_version_I(a,b,survey):

    x = 0
    i = a-1
    isPeak = False

    while(isPeak == False and i <= b):

        i += 1

        if(i == 0 and survey(0) > survey(1)):
            isPeak = True
            return 0
        else:  

            if(survey(i) > survey(i-1) and survey(i) > survey(i+1)):

                isPeak = True
                return i
            
            else:

                isPeak = False

    

def local_peak_function_version(a,b,survey):

    
    i = (a+b)//2
    

    if(survey(i) > survey(i-1) and survey(i) > survey(i+1)):

        return i

    elif(survey(i) < survey(i-1)):

        return local_peak_function_version(a,(a+b)//2,survey)

    else:

        return local_peak_function_version((a+b)//2,b,survey)
    
        
        


def nth_day_pw_R(n):

    if(n==1):
        return 'F'
    elif(n==2):
        return 'B'
    else:
        return nth_day_pw_R(n-2) + nth_day_pw_R(n-1)

print(nth_day_pw_R(40))
    

def nth_day_pw_I(n):

    

    x_1 = 'B'
    x_2 = 'F'
    
    

    for i in range(n-2):

        temp = x_1
        x_1 =  x_2 + x_1 
        x_2 = temp

    return x_1




def nth_day_pw(n):

    

    if(n==1):
        return 'F'
    
    if(n==2):
        return 'B'



    if(n%2 == 1):

            x = nth_day_pw((n+3)//2)
            y = nth_day_pw((n+1)//2)
            z = nth_day_pw((n-1)//2)

            result = ""

            for i in range(len(x)):

                if(x[i] == 'B'):

                    result = result + y

                else:

                    result = result + x

    return result


    if(n%2 == 0):


          x = nth_day_pw((n+2)//2)
          y = nth_day_pw((n)//2)
          

          result = ""

          for i in range(len(x)):

            if(x[i] == 'B'):

                    result = result + x

            else:

                    result = result + y

    return result
                          
    
    
    
    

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

    while (k > len(x)):

        i+=2
        x = nth_day_pw(i)

    return x[k-1]

    
     

#print(kth_letter_nth_day_pw(2,6))
#print(kth_letter_nth_day_pw(3,8))
#print(kth_letter_nth_day_pw_R(2,6))
#print(kth_letter_nth_day_pw_R(3,8))

#print(kth_letter_nth_day_pw(90,100))
#print(kth_letter_nth_day_pw(123456789,99999))
#print(kth_letter_nth_day_pw(123456789,9875))

#survey1 = lambda i: [4,5,2,7,8,2,1,2,3,4,2][i]
#print(local_peak_function_version(0,10,survey1))
#survey3 = lambda i: [1,2,3,4,5,6,5,4,3,2][i%10]
#print(local_peak_function_version(1,9,survey3))
#print(local_peak_function_version(11,19,survey3))
#survey2 = lambda i: i if i <= 1234567890 else (1234567890*2) - i - 1
#print(local_peak_function_version(0,12345678900,survey2))
print(nth_day_pw_R(5))     

