parent = {'Amy':'Ben', 'May':'Tom', 'Tom':'Ben',
          'Ben':'Howard', 'Howard':'George', 'Frank':'Amy',
            'Joe':'Bill', 'Bill':'Mary', 'Mary':'Philip', 'Simon':'Bill',
          'Zoe':'Mary'}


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

