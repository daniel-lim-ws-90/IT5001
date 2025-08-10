def common_char_i(name1,name2):

    len1 = len(name1)
    len2 = len(name2)
    len3 = 0
    count = 0
    
    if (len1>len2):
        len3 = len2
    else:
        len3 = len1

    for i in range(len3):

        if (name1[i] == name2[i]):

            count += 1
            
        elif (abs(ord(name1[i]) - ord(name2[i]))==32):

            count +=1

    return count
        
            

def common_char_r(name1,name2):

    len1 = len(name1)
    len2 = len(name2)
    len3 = 0
    count = 0
    
    if (len1>len2):
        len3 = len2
    else:
        len3 = len1

    if(len3 == 1):

        if (name1 == name2):

            return 1
            
        elif (abs(ord(name1) - ord(name2))==32):

            return 1

        else:

            return 0

    else:

        if (name1[0] == name2[0]):

            return 1 + common_char_r(name1[1:len3],name2[1:len3])
            
        elif (abs(ord(name1[0]) - ord(name2[0]))==32):

            return 1 + common_char_r(name1[1:len3],name2[1:len3])

        else:

            return 0 + common_char_r(name1[1:len3],name2[1:len3])

        

        

def common_char_u(name1,name2):

    return sum(x == y for x, y in zip(name1.lower(), name2.lower()))


def text_compression(text):

    textList = text.split(' ')
    lowerText = text.lower()
    lowerTextList = lowerText.split(' ')

    #print(lowerText)
    
    my_dict = {}

    for i in range(len(textList)):

        if(my_dict.get(lowerTextList[i]) == None and len(lowerTextList[i])>1):

            
            my_dict[lowerTextList[i]] = i

           

            
    for i in range(len(textList)):

        currentIndex = my_dict.get(textList[i].lower())

        if(currentIndex != None and i > currentIndex):
           
           textList[i] = str(currentIndex+1)
           
    return ' '.join(textList)


text7 ="Text compression will save the world from inefficiency Inefficiency is a blight on the world and its humanity"

text3 = "Do you wish me a good morning or mean that it is a good morning whether I want not or that you feel good this morning or that it is morning to be good on"


print(text_compression(text7))

print(text_compression(text3))

part0 = ['   ###   ',
'  #   #  ',
' #     # ',
' #     # ',
' #     # ',
'  #   #  ',
'   ###   ']


pic = [[' ', '#', '#', '#', ' ', '#', '#', '#', '#', '#', '#', '#', ' ', '#', '#', '#', '#', '#', '#', '#', ' ', ' ', ' ', '#', '#', '#', ' ', ' ', ' ', ' ', ' ', '#', '#', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', ' ', ' '], [' ', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', ' ', ' ', ' ', '#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', '#', ' ', ' ', ' ', '#', ' ', ' ', ' ', '#', ' ', ' ', ' ', '#', ' ', ' ', ' ', '#', '#', ' ', ' ', ' ', ' '], [' ', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', ' ', ' ', ' ', '#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', '#', ' ', '#', ' ', ' ', ' ', ' '], [' ', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', ' ', ' ', ' ', '#', '#', '#', '#', '#', '#', ' ', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', ' ', ' ', '#', ' ', ' ', ' ', ' '], [' ', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', '#', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', ' ', ' ', '#', ' ', ' ', ' ', ' '], [' ', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', ' ', ' ', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', ' ', '#', ' ', ' ', ' ', '#', ' ', ' ', ' ', '#', ' ', ' ', ' ', '#', ' ', ' ', ' ', ' ', '#', ' ', ' ', ' ', ' '], [' ', '#', '#', '#', ' ', ' ', ' ', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', '#', '#', '#', '#', ' ', ' ', ' ', ' ', '#', '#', '#', ' ', ' ', ' ', ' ', ' ', '#', '#', '#', ' ', ' ', ' ', '#', '#', '#', '#', '#', ' ', ' '], [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '], [' ', '#', '#', '#', '#', '#', '#', ' ', ' ', '#', '#', '#', '#', '#', '#', '#', ' ', ' ', '#', '#', '#', '#', '#', ' ', ' ', '#', ' ', ' ', ' ', ' ', '#', ' ', ' ', '#', '#', '#', '#', '#', ' ', ' ', '#', '#', '#', ' '], [' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', '#', ' ', ' ', ' ', '#', ' ', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', '#', '#', '#', ' '], [' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', '#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', '#', ' ', ' ', '#', ' ', ' ', ' ', '#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', '#', '#', '#', ' '], [' ', '#', '#', '#', '#', '#', '#', ' ', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', '#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', '#', '#', '#', ' ', ' ', ' ', ' ', ' ', '#', '#', '#', '#', '#', ' ', ' ', ' ', '#', ' ', ' '], [' ', '#', ' ', ' ', ' ', '#', ' ', ' ', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', '#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', '#', ' ', ' ', '#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', '#', ' ', ' ', ' ', ' ', ' '], [' ', '#', ' ', ' ', ' ', ' ', '#', ' ', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', '#', ' ', ' ', ' ', '#', ' ', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', '#', '#', '#', ' '], [' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', '#', '#', '#', '#', '#', '#', '#', ' ', ' ', '#', '#', '#', '#', '#', ' ', ' ', '#', ' ', ' ', ' ', ' ', '#', ' ', ' ', '#', '#', '#', '#', '#', ' ', ' ', '#', '#', '#', ' ']]
pic1 = [['.', '.', '.', '.', '.', '.', '.', '.', '.', '.'], ['.', '.', '#', '.', '#', '.', '.', '.', '.', '.'], ['.', '.', '.', '#', '.', '.', '.', '.', '.', '.'], ['.', '.', '#', '.', '#', '.', '#', '.', '.', '.'], ['.', '.', '.', '.', '.', '#', '.', '.', '.', '.'], ['.', '.', '.', '.', '#', '.', '#', '.', '.', '.'], ['.', '.', '.', '.', '.', '.', '.', '.', '.', '.']]
part1 = ['#.#','.#.','#.#']


def pattern_matching(picture,arraypart):



    collection = []


    count = 0

    for k in range(len(arraypart)):

        for l in range(len(arraypart[k])):

            if(arraypart[k][l] == '#'):

                count += 1
        
        

    for i in range(len(picture)-len(arraypart)):

        for j in range(len(picture[i])-len(arraypart[0])):

            accum = 0

            for k in range(len(arraypart)):

                for l in range (len(arraypart[k])):

                    if (arraypart[k][l] == picture[i+k][j+l] and arraypart[k][l] == '#'):

                        accum += 1
            
            if(accum == count):

                collection.append((i,j,i+len(arraypart)-1,j+len(arraypart[k])-1))


    return collection

                
                    
def convertToDictionary(mapfile):

     dictionaryString = {}

    
     with open(mapfile,'r') as f:
        
        for a_line in f:

            line = a_line.split()

            for i in range(1,len(line)):

                if(dictionaryString.get(line[i]) == None and line[i] != 'deadend' ):

                    dictionaryString[line[i]] = [line[0]]

                elif(line[i] != 'deadend'):

                    dictionaryString[line[i]].append(line[0])

                              
    
     return dictionaryString


def countSteps(key,dictionary):

    count = 0

    if(key == 'CountryA' ):

        return 1

    else:

        for i in range(len(dictionary[key])):
            
            count = count + countSteps(dictionary[key][i],dictionary)

        return count
        
                       
  

def strategic_count(mapfile):

    dictionary = convertToDictionary(mapfile)

    #print(dictionary)


    return countSteps("capitalB",dictionary)

# for your testing out
# Do not include them in your submission
print(strategic_count('mapfile1.txt')) #ans = 4
print(strategic_count('mapfile2.txt')) #ans = 5
    
            

    
    

# for your testing only,
#please comment or delete it when you submit it

#mTightPrint(pic1)
#mTightPrint(part1)
print(pattern_matching(pic1,part1))
