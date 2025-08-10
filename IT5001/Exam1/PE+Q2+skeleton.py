
from pprint import pprint

print("Part 2")
psrlsdict = {0:'scissor',1:'paper',2:'rock',3:'lizard',4:'Spock'}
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


p1moves = [1,2,3,0,4,4,0]
p2moves = [2,4,1,4,3,0,2]
#print(nP1Wins(p1moves,p2moves))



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

p1moves = [3,2,1]
p2moves = [1,2,3]
print(nP1Wins(p1moves,p2moves))
newp1moves = findWinningSeq(p1moves,p2moves)
print(newp1moves)
print(nP1Wins(newp1moves[0],p2moves))

p1moves = [1,2,3,0,4,4,0]
p2moves = [2,4,1,4,3,0,2]
print(nP1Wins(p1moves,p2moves))
newp1moves = findWinningSeq(p1moves,p2moves)
print(newp1moves)
print(nP1Wins(newp1moves[0],p2moves))


