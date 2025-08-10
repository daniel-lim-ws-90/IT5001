guide = {'a': 'm', 'b': 'a', 'c': 'c', 'd': 'y', 'e': 't', 'f': 'v', 'g': 'o', 'h': 'u',
'i': 'x', 'j': 'e', 'k': 'j', 'l': 'w', 'm': 'f', 'n': 'z', 'o': 'd', 'p': 'l',
'q': 'i', 'r': 'k', 's': 'h', 't': 'n', 'u': 'g', 'v': 'b', 'w': 'q', 'x': 's',
'y': 'p', 'z': 'r'}

msg="esbtr dgh abzqg! vhe ghz yzqtcjxx qx qt btgesjz cbxepj!"

d1 = {'D': 'W', '1': 'W', 'Z': 'W', 'C': 'T', '3': 'T', 'F': 'T', '0': '.', '2': '.', '4': '.', 'B': '^', '+': '^', ';': '^', 'Q': 'E', '7': 'E', '8': 'E', 'X': 'M', 'P': 'M', '!': 'M', '(': ':', ')': ':', '9': ':', '*': ' ', '|': ' ', '#': ' '}
d2 = {'C': 'W', '3': 'W', 'F': 'W', '0': 'T', '2': 'T', '4': 'T', 'B': '.', '+': '.', ';': '.', 'Q': '^', '7': '^', '8': '^', 'D': 'E', '1': 'E', 'Z': 'E', '(': 'M', ')': 'M', '9': 'M', '*': ':', '|': ':', '#': ':', 'X': ' ', 'P': ' ', '!': ' '}

parent = {'Amy':'Ben', 'May':'Tom', 'Tom':'Ben',
          'Ben':'Howard', 'Howard':'George', 'Frank':'Amy',
            'Joe':'Bill', 'Bill':'Mary', 'Mary':'Philip', 'Simon':'Bill',
          'Zoe':'Mary'}

def decipher_message(msg,guide):
    
    copymsg = ''
    
    for i in range(len(msg)):

      
        if(guide.get(msg[i]) != None):
            
            copymsg += (guide.get(msg[i]))

        else:

            copymsg += msg[i]
    
    
    return copymsg


      
def decode_map(mapfile,ddict,outfile):


    open(outfile, "w").close()

    g = open(outfile, "a")
    

    with open(mapfile,'r') as f:
        
        for a_line in f:

            stringLine = a_line

            translateString = decipher_message(stringLine,ddict)

            g.writelines([translateString])

            
            
    
    f.close()
    g.close()


def pattern_matching(picture):

    arraypart = ['.T.','TTT','.T.']
        
        

    for i in range(len(picture)-len(arraypart)):

        for j in range(len(picture[i])-len(arraypart[0])):

            accum = 0

            for k in range(len(arraypart)):

                for l in range (len(arraypart[k])):

                    if (arraypart[k][l] == picture[i+k][j+l]):
                        
                        if(k==0 and l==1):
                            
                            accum += 1
                        
                        if(k==1):
                            
                            accum +=1
                        
                        if(k==2 and l == 1):
                            
                            accum += 1
                            

            
            if(accum == 5):

                return (i+1,j+1)


    


def find_treasure(mapfile):

     picture = []

    
     with open(mapfile,'r') as f:
        
        for a_line in f:

            picture.append(a_line)
    
     return pattern_matching(picture)


def is_ancestor(name1,name2,parent): # check if name1 is an ancestor of name2

    x = name2
    flag = False
    i = 0
    
    while(x != None and i < len(parent)):

        x = parent.get(x)
        i += 1

        if(x == name1):

            flag = True
            break

    return flag
            

def is_related(name1,name2,parent):


    flag = False
    length = 0
    
    x = name1
    ancestorList1 = []
    i = 0

    while(x != None and i < len(parent)):

        x = parent.get(x)
        if(x != None):

            ancestorList1.append(x)
                
        i += 1

    y = name2
    ancestorList2 = []
    j = 0

    while(y != None and j < len(parent)):

        y = parent.get(y)
        if(y != None):

            ancestorList2.append(y)
        
        j += 1


    ancestorList1.sort()
    ancestorList2.sort()

    print(ancestorList1)
    print(ancestorList2)
    
    if(len(ancestorList1) < len(ancestorList2)):

        length= len(ancestorList1)

    else:

        length = len(ancestorList2)

    for i in range(length):

        if(ancestorList1[i] == ancestorList2[i]):

            flag = True

    for i in range(len(ancestorList1)):

        if(ancestorList1[i] == name2 ):


            flag = True

    for i in range(len(ancestorList2)):

        if(ancestorList2[i] == name1 ):

            flag = True
    

    

    return flag
        



def is_anagram(word1, word2):

    word_dictionary1 = {}
    word_dictionary2 = {}

    for i in range(len(word1)):

        if(word_dictionary1.get(word1[i])== None and (word1[i])!= ' '):

            word_dictionary1[word1[i]] = 1

        elif((word1[i])!= ' '):

            word_dictionary1[word1[i]] += 1


    for i in range(len(word2)):

        if(word_dictionary2.get(word2[i])== None and (word2[i])!= ' '):

            word_dictionary2[word2[i]] = 1

        elif((word2[i])!= ' '):

            word_dictionary2[word2[i]] += 1

   


    return (word_dictionary1 == word_dictionary2)


def to_dict(keyL):

    dictionary = {}

    for i in range(len(keyL)):

        if(len(keyL[i])==0):

            dictionary[""] = i

        for j in range (len(keyL[i])):

            dictionary[keyL[i][j]] = i

    return dictionary



def to_list(keyD):

    dictionary = {}

    result = []

    for key, value in keyD.items():

        if(dictionary.get(str(value))==None):

            dictionary[str(value)] = key

        else:

            dictionary[str(value)] = dictionary[str(value)]+key

    #print(dictionary)


    for j in dictionary:

        result.append(dictionary[str(j)])


    return result


def to_num(inputString):

    result = ''

    dictionary = to_dict([' ', '', 'abc', 'def', 'ghi', 'jkl', 'mno','pqrs', 'tuv', 'wxyz'])

    for i in range(len(inputString)):

        x = str(dictionary[inputString[i]])

        result = result + x

    return result


def addletter(array, letter):

    for i in range(len(array)):

        array[i] = array[i] + letter

    return array



def to_letters_r(num, array):


    result = []

    if (len(num) == 1):

        stringNumber = int(num[0])
        

        for i in range(len(array[stringNumber])):

            result = result + [array[stringNumber][i]]

        return result

    

    else:

        stringNumber = int(num[-1])

        for i in range(len(array[stringNumber])):

            result = result + addletter(to_letters_r(num[:-1], array), array[stringNumber][i])

        return result

    

def climbStairs(m):

    if(m == 1):

        return 1

    elif(m == 2):

        return 2

    else:

        return 2*climbStairs(m-2) + climbStairs(m-1)


    

            
    

#4058808        
print(to_dict([' ', '', 'abc', 'def', 'ghi', 'jkl', 'mno','pqrs', 'tuv', 'wxyz']))

print(to_list({' ': 0, '': 1, 'a': 2, 'b': 2, 'c': 2, 'd': 3, 'e': 3, 'f': 3, 'g': 4, 'h': 4, 'i': 4, 'j': 5, 'k': 5, 'l': 5, 'm': 6, 'n': 6, 'o': 6, 'p': 7, 'q': 7, 'r': 7, 's': 7, 't': 8, 'u': 8, 'v': 8, 'w': 9, 'x': 9, 'y': 9, 'z': 9}))

print(to_num('i luv u'))

print(to_letters_r('4058808', [' ', '', 'abc', 'def', 'ghi', 'jkl', 'mno','pqrs', 'tuv', 'wxyz']))

print(climbStairs(3))

'''
print(is_anagram('eleven plus two', 'twelve plus one'))

print("Map 1")
decode_map('encoded_map.txt',d1,'decoded_map.txt')
print(find_treasure('decoded_map.txt'))

# Uncomment the following for your test cases

print("Map 2")
decode_map('encoded_map2.txt',d1,'decoded_map2.txt')
print(find_treasure('decoded_map2.txt'))

print("Map 3")
decode_map('encoded_map3.txt',d1,'decoded_map3.txt')
print(find_treasure('decoded_map3.txt'))

print("Map 5")
decode_map('encoded_map5.txt',d1,'decoded_map5.txt')
print(find_treasure('decoded_map5.txt'))

print("Map 1 B")
decode_map('encoded_mapB.txt',d2,'decoded_mapB.txt')
print(find_treasure('decoded_mapB.txt'))

print("Is Mary an ancestor of Simon?")
print(is_ancestor('Mary','Simon',parent))
print("Is Zoe an ancestor of Joe?")
print(is_ancestor('Zoe','Joe',parent))
print()


print("Is Joe is_related to Philip?")
print(is_related('Joe','Philip',parent))
print("Is Amy is_related to May?")
print(is_related('Amy','May',parent))
print("Is Amy is_related to Philip?")
print(is_related('Amy','Philip',parent))    
print()


parent['Ben']='Philip' #modify the dictionary so that Philip is Ben's parent
print("After Philip became Ben\'s parent...")
print("Is Amy is_related to Philip?")
print(is_related('Amy','Philip',parent))

'''
