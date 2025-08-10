
#assume size of survey > 1 and they are not the same value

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

#print(local_peak_array_version([4,5,2,7,8,2,1,2,3,4,8]))
def local_peak_function_version(a,b,survey):

    
    i = (a+b)//2
    

    if(survey(i) > survey(i-1) and survey(i) > survey(i+1)):

        return i

    elif(survey(i) < survey(i-1)):

        return local_peak_function_version(a,(a+b)//2,survey)

    else:

        return local_peak_function_version((a+b)//2,b,survey)

survey1 = lambda i: [4,5,2,7,8,2,1,2,3,4,2][i]
print(local_peak_function_version(0,10,survey1))
survey3 = lambda i: [1,2,3,4,5,6,5,4,3,2][i%10]
print(local_peak_function_version(1,9,survey3))
print(local_peak_function_version(11,19,survey3))


