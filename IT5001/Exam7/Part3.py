def perimeterCount(array, i, j):

    count = 0
    
    if array[i][j] == 1 and i > 0 and array[i - 1][j] == 0:

        count += 1

    if array[i][j] == 1 and i < len(array)-1 and array[i + 1][j] == 0:

        count += 1

    if array[i][j] == 1 and j > 0 and array[i][j - 1] == 0:

        count += 1
    
    if array[i][j] == 1 and j < len(array[0]) - 1 and array[i][j + 1] == 0:

        count += 1
    
    if array[i][j] == 1 and i == 0:

        count += 1

    if array[i][j] == 1 and i == len(array)-1 :

        count += 1

    if array[i][j] == 1 and j == 0 :

        count += 1
    
    if array[i][j] == 1 and j == len(array[0]) - 1:

        count += 1

    array[i][j] = 2
    
    return count


def depthRecursion(pic,i,j, count):

        count[0] += perimeterCount(pic, i, j)

    
        if( i > 0 and pic[i-1][j] == 1 ):
            
             depthRecursion(pic,i-1,j, count)
            

        if( j > 0 and pic[i][j-1] == 1 ):

             depthRecursion(pic,i,j-1, count)
            

        if( i < len(pic)-1 and pic[i+1][j] == 1 ):

             depthRecursion(pic,i+1,j, count)
            

        if( j < len(pic[0])-1 and pic[i][j+1] == 1 ):

             depthRecursion(pic,i,j+1, count)
            

        return

def total_perimeter(arraypic):

    count= [0]

    for i in range(len(arraypic)):

        for j in range(len(arraypic[0])):

            if(arraypic[i][j] == 1):

                depthRecursion(arraypic,i,j,count)       

    
    return count[0]


def max_island_perimeter(arraypic):

    count= [0]
    maxArray = []

    for i in range(len(arraypic)):

        for j in range(len(arraypic[0])):

            if(arraypic[i][j] == 1):

                depthRecursion(arraypic,i,j,count)       
                maxArray.append(count[0])
                count[0] = 0

    maxArray.sort()
    return maxArray[-1]
