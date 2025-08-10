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

# for your testing out
# Do not include them in your submission

print(common_char_i('Mark','Mary'))
print(common_char_i('Brandy','Flank'))
print(common_char_i('Larry','Clark'))
print(common_char_i('Teddy','Andy'))
print(common_char_i('McDonald','Andrey'))
print(common_char_r('Mark','Mary'))
print(common_char_r('Brandy','Flank'))
print(common_char_r('Larry','Clark'))
print(common_char_r('Teddy','Andy'))
print(common_char_r('McDonald','Andrey'))   
print(common_char_u('Mark','Mary'))
print(common_char_u('Brandy','Flank'))
print(common_char_u('Larry','Clark'))
print(common_char_u('McDonald','Andrey'))
print(common_char_u('Teddy','Andy'))

