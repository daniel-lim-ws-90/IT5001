s ='abcdef' 
inputList = [3.1415, True, 42, '88',66,77, (1,2),[1,[2]]]
inputWave = [2190, 4354, 6463, 8492, 10416, 12211, 13856, 15336, 16635, 17745, 18655, 19365, 19876, 20191, 20318, 20270, 20057, 19694, 19199, 18589, 17882, 17095, 16241, 15337, 14395, 13426, 12436, 11433, 10420, 9399, 8372, 7335, 6287, 5229, 4156, 3069, 1968, 856, -264, -1388, -2508, -3612, -4688, -5719, -6690, -7581, -8373, -9048, -9588, -9975, -10196, -10238, -10093, -9756, -9227, -8508, -7610, -6542, -5324, -3975, -2521, -986, 597, 2204, 3802, 5359, 6846, 8234, 9497, 10611, 11560, 12327, 12902, 13279, 13457, 13439, 13232, 12846, 12297, 11599, 10772, 9834, 8806, 7707, 6556, 5369, 4160, 2943, 1729, 523, -669, -1848, -3012, -4165, -5308, -6445, -7576, -8705, -9833, -10959, -12080, -13191, -14285, -15353, -16380, -17351, -18252, -19061, -19760, -20329, -20748, -20997, -21061, -20926, -20579, -20013, -19225, -18215, -16990, -15559, -13939, -12148, -10210, -8152, -6004, -3799, -1569, 649, 2826, 4929, 6927, 8791, 10499, 12029, 13365, 14496, 15416, 16122, 16619, 16912, 17013, 16935, 16697, 16314, 15807, 15196, 14500, 13739, 12926, 12078, 11205, 10316, 9418, 8514, 7607, 6696, 5780, 4853, 3914, 2960, 1987, 996, -13, -1041, -2083, -3131, -4176, -5205, -6203, -7152, -8035, -8833, -9524, -10090, -10511, -10772, -10857, -10756, -10461, -9968, -9279, -8399, -7339, -6112, -4738, -3239, -1642, 24, 1731, 3446, 5137, 6774, 8325, 9763, 11061, 12198, 13155, 13919, 14482, 14838, 14990, 14941, 14699, 14277, 13691, 12957, 12094, 11121, 10059, 8927, 7744, 6524, 5283, 4032, 2780, 1536, 303, -917, -2127, -3327, -4520, -5708, -6894, -8078, -9261, -10441, -11614, -12775, -13915, -15022, -16084, -17085, -18006, -18831, -19540, -20113, -20531, -20776, -20831, -20684, -20327, -19751, -18955, -17940, -16715, -15290, -13681, -11909, -9998, -7974, -5866, -3707, -1529, 634, 2754, 4799, 6740, 8551, 10208, 11693, 12992, 14093, 14991, 15686, 16177, 16473,
             16584, 16525, 16311, 15958, 15487, 14915, 14262, 13548, 12787, 11997, 11189, 10377, 9570, 8775, 7999, 7247, 6523, 5828, 5166, 4539, 3947, 3395, 2882, 2413, 1988, 1608, 1275, 989, 747, 547, 386, 258, 156, 73]

print(s[:-1])

def describe_data(L):
    dataType = ""
    for i in L:
            dataType = str(type(i))
            print("The type of the element "+str(i)+" is "+dataType)
        
    


def howManyInt(l):
    count=0
    
    dataType = ""
    for i in l:
            dataType = str(type(i))
            if(dataType == "<class 'int'>"):
                count += 1

    
    return count

def filter_wave(wave, times):
    
    copyWave = wave.copy()
    copyWave.append(0)
    copyWave.insert(0, 0)
    newWave = []

    
    for j in range(times):
        
        for i in range(1,len(wave)+1):
            value = copyWave[i-1] * 0.2 + copyWave[i]*0.6 + copyWave[i+1]*0.2
            newWave.append(int(value))

        if(j<times-1):
            
            copyWave.clear()
            copyWave = newWave.copy()
            copyWave.append(0)
            copyWave.insert(0,0)
            newWave.clear()
        

        
    
    return newWave


def matchResistors(R,n):

    sortedR = list(R)
    sortedR.sort()
    rList = []

    leftPointer = 0
    rightPointer = len(R)-1

    while(leftPointer < rightPointer):

        if(sortedR[leftPointer] + sortedR[rightPointer] == n):

            thisTuple = (sortedR[leftPointer], sortedR[rightPointer])
            rList.append(thisTuple)
            leftPointer += 1
            rightPointer -= 1

        elif(sortedR[leftPointer] + sortedR[rightPointer] < n):

            leftPointer += 1

        else:

            rightPointer -= 1

    return rList



def matchResistors_dictionary(R,n):


    dictionaryR = {}
    result = []

    for i in range(len(R)):

        if (dictionaryR.get(R[i])==None):

            dictionaryR[R[i]] = 1

        else:

            dictionaryR[R[i]] += 1



    for i in range(len(R)):

        x = n - R[i]

        if(dictionaryR.get(x)==None or dictionaryR.get(x) < 1 or dictionaryR.get(R[i]) < 1):

           continue

        else:

            dictionaryR[x] = dictionaryR[x]-1
            dictionaryR[R[i]] = dictionaryR[R[i]]-1
            result.append((R[i],x))


    return result
        

        

        



def make_module(code, units):
 return (code, units)

def make_units(lec, tut, lab, hw, prep):
 return (lec, tut, lab, hw, prep)

def get_module_code(mod):
 return mod[0]

def get_module_units(mod):
 return mod[1][0] + mod[1][1] + mod[1][2] + mod[1][3] + mod[1][4]


def make_empty_schedule():
    return []

def add_class(mod, schedule):
    schedule.append(mod)

def total_scheduled_units(schedule):
    count = 0
    for i in schedule:
        count += i[1]

    return count

def drop_class(mod, schedule):
    schedule.remove(mod)

def credit_limit(schedule, max_credit):
    sort_schedule = sorted(schedule, key=lambda tup: tup[1])
    totalUnits = total_scheduled_units(schedule)

    while (totalUnits > max_credit):
        sort_schedule.pop(0)

    return sort_schedule



def credi_limit_I(schedule, max_credit):

    x = len(schedule)

    binary_list = []
    result = []

    for i in range(1,2**x):

        string = '0'*(x-len(bin(i)[2:]))+bin(i)[2:]

        binary_list.append(string)
        

    sum = 0

    print(binary_list)

    for i in range(len(binary_list)):

        guess = 0
        guess_array = []

        for j in range(len(binary_list[i])):

            

            if(binary_list[i][j] == '1'):

                guess += schedule[j][1]
                guess_array.append(schedule[j])


        if( guess <= max_credit and sum < guess):

            result = guess_array.copy()
            sum = guess
            guess_array.clear()

        else:

            guess_array.clear()

        

            


    return result

            

                       
        

#dynamic programming
#optimal solution of small problem to optimal solution to big problem

#first module, do we include or not
#yes, then try and optimize [2,3,4,5], max_credit-1
#no, then try [2,3,4,5], max_credit
#to include or not to include

def sum_array(input_List):

    counter = 0
    for i in range(len(input_List)):
        counter += input_List[i]
    return counter
        


    

print(matchResistors((10,12,40,12,10),22))

print(matchResistors((1,5,5,9,1),10))

print(matchResistors_dictionary((10,12,40,12,10),22))

print(matchResistors_dictionary((1,5,5,9,1),10))

print(credi_limit_I([('CS4721',4),('CS4721',4),('CS4341',4),('CS4321',5)], 11))
            

      


