def text_compression(text):

    textList = text.split(' ')
    lowerText = text.lower()
    lowerTextList = lowerText.split(' ')

    #print(lowerText)
    
    my_dict = {}

    for i in range(len(textList)):

        if(my_dict.get(lowerTextList[i]) == None and len(lowerTextList[i])>1):

            
            my_dict[lowerTextList[i]] = i

           

            
    for i in range(len(textList)):

        currentIndex = my_dict.get(textList[i].lower())

        if(currentIndex != None and i > currentIndex):
           
           textList[i] = str(currentIndex+1)
           
    return ' '.join(textList)


# for your testing out
# Do not include them in your submission

text2 = 'To be or not to be'
text3 = 'Do you wish me a good morning or mean that it is a good morning whether I want not or that you feel good this morning or that it is morning to be good on'
text7 = 'Text compression will save the world from inefficiency Inefficiency is a blight on the world and its humanity'
print(text_compression(text2))
print(text_compression(text3))
print(text_compression(text7))    

