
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

