def fragment(filename,word):

    word_dict = {}
    word_array = []
    text = open(filename, 'r')
    final = []
    
    while True:
        line = text.readline()
        if not line:
            break

        word_array.append(line.strip())
        word_dict[line.strip()] = 1

    #print(word_array)
    #print(word_dict)

    n = len(word_array)
    
    for i in range(n):

        first = word_array[i]
        result = word.split(first)

        if len(result) == 2 and result[0] == '':

            second = result[1]

            if word_dict.get(second) == 1:

                final.append((first,second))


    return final
    
