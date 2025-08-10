from pprint import pprint

def str_to_two_d(pic):
    finalResult = []
    for objString in pic:
        array = []
        for i in range(len(objString)):
            array.append(objString[i])
            
        
        finalResult.append(array)
    
    return finalResult
    
def two_d_to_str(pic):
    finalResult = []
    for array in pic:
        stringVal = ''.join(array)
        finalResult.append(stringVal)
    
    return finalResult
    

def pic_diff(pic1,pic2):
    
    pic1A = str_to_two_d(pic1)
    pic2A = str_to_two_d(pic2)
    pic1RowLength= len(pic1[0])
    pic1ColLength = len(pic1)
    pic2RowLength= len(pic2[0])
    pic2ColLength = len(pic2)
    rowLength = 0
    colLength = 0
    minRowLength = 0
    minColLength = 0
    if(pic1RowLength < pic2RowLength):
        minRowLength = pic1RowLength
        rowLength = pic2RowLength
    else:
        minRowLength = pic2RowLength
        rowLength = pic1RowLength
    if(pic1ColLength < pic2ColLength):
        minColLength = pic1ColLength
        colLength = pic2ColLength
        
    else:
        minColLength = pic2ColLength
        colLength = pic1ColLength
    
    
    finalpic = []
    for i in range(colLength):
        string0 = '0'*rowLength
        finalpic.append(string0)
    finalpicA = str_to_two_d(finalpic)
    for i in range(colLength):
        for j in range(rowLength):
            if(i < minColLength and j < minRowLength and pic1A[i][j] == pic2A[i][j]):
                finalpicA[i][j] = '='
            elif(i < minColLength and j < minRowLength and pic1A[i][j] != pic2A[i][j]):
                finalpicA[i][j] = 'X'
            elif(i < len(pic1) and j < len(pic1[0])):
                finalpicA[i][j] = '1'
            elif(i < len(pic2) and j < len(pic2[0])):
                finalpicA[i][j] = '2'
                
    finalpicS = two_d_to_str(finalpicA)
    
    return finalpicS


def depthRecursion(pic,i,j):

        pic[i][j] = '#'
    
        if( i > 0 and pic[i-1][j] == '.' ):
            
             depthRecursion(pic,i-1,j)
            

        if( j > 0 and pic[i][j-1] == '.' ):

             depthRecursion(pic,i,j-1)
            

        if( i < len(pic)-1 and pic[i+1][j] == '.' ):

             depthRecursion(pic,i+1,j)
            

        if( j < len(pic[0])-1 and pic[i][j+1] == '.' ):

             depthRecursion(pic,i,j+1)
            

        return
      

    


def count_cells(pic):

    count=0

    arraypic = str_to_two_d(pic)

    for i in range(len(arraypic)):

        for j in range(len(arraypic[0])):

            if(arraypic[i][j] == '.'):

                count += 1
                depthRecursion(arraypic,i,j)       

    
    return count




# for your testing
def mTightPrint(m):
    for row in m:
        print(''.join(row))

   

# These are some sample pic for you in string formats
pic1 = ['##########', '##..######', '#....#####', '#....##.##', '##..##...#', '#######.##']
pic1b = ['##########', '##..######', '#....#####', '##..###.##', '######...#', '#######.##']
pic1c = ['#############', '##..#########', '#....########', '##..###.#####', '######...####']
pic2 = ['#################', '##....###########', '#......##########', '#......####..####', '##....####....###', '###########..####', '###.#############', '##...############', '###.###########..', '##############...']
pic2b = ['#################', '###..############', '##....#####...###', '##....####.....##', '###..#####.....##', '###########...###', '####.############', '###...###########', '####.##########..', '##############...']
pic3 = ['..###########', '##..#####..##', '#....###....#', '##..###.#..##', '######...####', '######...####', '#######.#####']
# remember NOT to submit them to your Coursemology submission

print(count_cells(pic3))
