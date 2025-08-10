def alpha2num(s):
    
    value = ord(s)
    
    if(value > 96 and value < 123):
        return value - 96
    
    elif(value > 64 and value < 91):
        return value - 64
        
    else:
        return 0
    

def strValueI(s):
    
    count = 0
    for i in s:
        count += alpha2num(i)
    return count
        


def strValueR(s):
    
    if(len(s) == 1):
        return alpha2num(s[0])
    else:
        return alpha2num(s[0]) + strValueR(s[1:])

matrix = [[0,1,0,1,0],[0,0,1,0,1],[1,0,0,1,0],[0,1,0,0,1],[1,0,1,0,0]]



def psrlsWhoWin(x,y):

    if (matrix[x][y] == 1 and matrix[y][x] == 0):
        
        return 1
    
    elif(matrix[x][y] == 0 and matrix[y][x] == 1):
        
        return 2
    
    else:
        
        return 0



def nP1Wins(x,y):

    count = 0
    
    for i in range(len(x)):

        #print(psrlsWhoWin(x[i],y[i]))
        
        if(psrlsWhoWin(x[i],y[i])==1 ):
            count +=1
    
    return count

def countZero(array,j):

    count = 0

    for i in range(len(array)):

        if(array[i][j] == 0):

            count += 1

    return count




def findWinningSeq(p1moves,p2moves):

    winningArray1 = []
    winningArray2 = []
    finalResult = []
    resultArray = []

    binaryList = []
    

    for i in range(len(p2moves)):

        winningArray1.append((p2moves[i]+2)%5)
        winningArray2.append((p2moves[i]+4)%5)

    

    for i in range(2**len(p2moves)):

        binString = str(bin(i))[2:]
        binString = '0'*(len(p2moves)-len(binString)) + binString
        binaryList.append(binString)

    

    for binaryString in binaryList:

        combination = []

        for i in range(len(binaryString)):

            if(binaryString[i] == '0'):
                

                combination.append(winningArray1[i])
                
            else:

                combination.append(winningArray2[i])

        resultArray.append(combination)

    

    sortedResultArray = [row[:] for row in resultArray]
    sortedP1 = sorted(p1moves)

    for array in sortedResultArray:
        array.sort()

        

    for i in range(len(sortedResultArray)):

        if(sortedResultArray[i] == sortedP1):
            finalResult.append(resultArray[i])

    return finalResult

    


   

    

        
def findWinningSeqDraft(p1moves,p2moves):

    winningArray1 = []
    winningArray2 = []
    finalArray1 = [-1]*(len(p2moves))
    resultArray = []
    

    for i in range(len(p2moves)):

        winningArray1.append((p2moves[i]+2)%5)
        winningArray2.append((p2moves[i]+4)%5)

    for i in range(len(p1moves)):

        checkArray=[]

        for j in range(len(winningArray1)):

            if(p1moves[i] == winningArray1[j] or p1moves[i] == winningArray2[j]):

                checkArray.append(1)

            else:

                checkArray.append(0)

        resultArray.append(checkArray)

    #print(resultArray)


    for i in range(len(resultArray)):

        for j in range(len(resultArray)):

            if(resultArray[i][j] == 1):

                resultArray[i][j] = countZero(resultArray,j)

            

    #print(resultArray)


NODinAMonth = (31,28,31,30,31,30,31,31,30,31,30,31)

def doy(month,day):

    counterDays = 0
    
    for i in range(month -1):

        counterDays += NODinAMonth[i]

    counterDays += day
        
    
    return counterDays

travelDates = (('Amy',2,14), ('Bill',2,24),('Cid',1,2),('David',2,27),
               ('Ed',1,31),('Frank',3,28),('Gary',3,11),('Ian',1,31))

def listLOA(rd,month,day):

    loaList = []
    currentDay = doy(month,day)
    

    for i in range(len(rd)):

        travelDay = doy(rd[i][1],rd[i][2])

        

        if( travelDay <= currentDay and currentDay < travelDay + 15 ):
            loaList.append(rd[i])

        
    
    loaList.sort(key=lambda tup: tup[0])

    return loaList
      



#print(listLOA(travelDates,2,28))


def firstBestMeetingDate(rd,month):
    
    monthDays = NODinAMonth[month-1]

        
    absentee = len(listLOA(rd,month,0))
    
    
    goodDate = [1,absentee]

    
    for i in range(monthDays):
        
        if( len(listLOA(rd,month,i)) < absentee):
            
            absentee = len(listLOA(rd,month,i))
            goodDate[0] = i
            goodDate[1] = absentee
    
    goodDate[1] = len(rd)-absentee
    
    return tuple(goodDate)

#print(listLOA(travelDates,2,27))
    
                

                
#print(nP1Wins([1,2,3,0,4,4,0],[2,4,1,4,3,0,2]))

#print(findWinningSeq([3,2,1],[1,2,3]))

#print([4, 1, 0, 3, 0, 2, 4])

#print(findWinningSeq([4,1,0,3,0,2,4],[2,4,1,4,3,0,2]))
