def createZeroMatrix(r,c):
    output = []
    for i in range(r):
        row = []
        for j in range(c):
            row.append(0)
        output.append(row)
    return output

def printTTT(game):
    for i in range(3):
        print(f'{game[i][0]}|{game[i][1]}|{game[i][2]}')
        if i !=2:
            print( '-----')
piece = ['X','O']



def checkValidMove(game,inp):

    validNumbersDict = {'1':True, '2':True, '3':True, '4': True, '5': True, '6': True, '7':True, '8':True, '9' :True}

    stringInput = str(inp)

    inputNum = inp

    if(validNumbersDict.get(stringInput) != True):

        return False  

    i = 0

    while(inputNum > 3):

        inputNum -= 3
        i += 1

    j = inputNum - 1
        

    if(game[i][j] == 'X' or game[i][j] == 'O'):


        return False

    else:


        return True

        


def check3(array):

    count = 0
    
    start = array[0]

    for i in range(1,3):

        if (array[i]==start):

            count += 1

    if(count == 2 and ((start == 'X') or (start == 'O'))):

        return start

    else:

        return False

   
        

def checkWin(game):

    result = False
    

    for array in game:

            result = check3(array)
            
            if(result != False):
                
                return result


    for i in range(3):

            result = check3([row[i] for row in game])
            
            if(result != False):
                
                return result

    
    diagonalList1 = []

    for i in range(3):
        
       diagonalList1.append(game[i][i])

    result = check3(diagonalList1)
    
    if(result != False):
        
        return result

    
    
    diagonalList2 = []

    for i in range(3):

        diagonalList2.append(game[2-i][i])

    result = check3(diagonalList2)
    
    if(result != False):
        
        return result
  
    return result




'''
def tttGamePlay():
    game = createZeroMatrix(3,3)
    for i in range(3):
        for j in range(3):
            game[i][j] = i*3+j+1
    player = 0

    printTTT(game)
    for i in range(9): # Anyhow play 9 times
        print()
        pos = int(input(f'Player {piece[player]} move:')) - 1
        game[pos//3][pos%3] = piece[player]
        player = 1 - player
        printTTT(game)
'''


def tttGamePlay():
    
    game = createZeroMatrix(3,3)
    
    for i in range(3):
        for j in range(3):
            game[i][j] = i*3+j+1
    player = 0

    printTTT(game)
    print()
    
    for i in range(9): # Anyhow play 9 times

        
        pos = int(input(f'Player {piece[player]} move:')) - 1
        
        
        if(checkValidMove(game,pos+1)==True):
            
            
                game[pos//3][pos%3] = piece[player]
                printTTT(game)
                player = 1 - player

                if(checkWin(game) != False):
                    print('Player ' + checkWin(game) + ' won!' )
                    return
                else:
                    print()
                
            
        else:
            
            print('Invalid move!')
            i = i-1
            
        
        

        

#game1 = [[1,2,3],[4,5,6],[7,8,9]]
#game2 = [['X',2,3],['X',5,6],['X',8,9]]
#game3 = [['O',2,3],[4,'O',6],[7,'O',9]]
#game4 = [['X',2,'X'],[4,'O',6],['X','O','X']]
#game5 = [['X','X','O'],['X','O','X'],['O','X','X']]

#print(checkWin(game1))
#print(checkWin(game2))
#print(checkWin(game3))
#print(checkWin(game4))
#print(checkWin(game5))

'''
checkValidMove(game4, 1)
print()
checkValidMove(game1, 2)
print()
checkValidMove(game2, 3)
print()
checkValidMove(game4, 4)
print()
checkValidMove(game5, 5)
print()
checkValidMove(game2, 6)
print()
checkValidMove(game2, 7)
print()
checkValidMove(game2, 8)
print()
checkValidMove(game2, 9)

'''




tttGamePlay()
