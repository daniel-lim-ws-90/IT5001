def prefix(s1,s2):

    array1 = s1.split(s2)
    array2 = s2.split(s1)

    if array1[0] == '':

        return True

    elif array2[0] == '':

        return True

    else:

        return False


def check_prefix(seq):
    
    wordDict = {}
    
    for word in seq:

        wordDict[word] = 1

    for word in seq:

        n = len(word)

        for i in range(1, n-1):

            prefix = word[:i]

            if wordDict.get(prefix) == 1:

                return True
        
    return False
