from pprint import pprint

def clean_text(filename,minlen):

    result = []
      

    with open(filename,'r') as f:
        
        for a_line in f:
            

            line_split = a_line.split()
            

            for x in line_split:

               
                    tidy=[]

                    for y in x:

                        if(y.isalpha()):

                            tidy.append(y.lower())

                    if(len(tidy) > minlen):
                        result.append(''.join(tidy))

    return result

                
                

def text_analytics(text,n):

    dict1={}
    dict2={}
    result = []

    for word in text:

        if(dict1.get(word)==None):

            dict1[word] = 1

        else:

            dict1[word] += 1

    

    for key,val in dict1.items():
        
        if(dict2.get(val)==None):

            dict2[val] = [key]

        else:

            dict2[val].append(key)
        

    

    for key,val in dict2.items():
        
        x = set(val)
        dict2[key]=x

    
    dict3 = dict(sorted(dict2.items(),reverse=True))

    if(len(dict3) < n):

        return dict3

        
    else:

        return {key:value for key,value in list(dict3.items())[0:n]}

   
    
    


print(clean_text('gruffalo+first+para.txt',5))
print(text_analytics(clean_text('cinderella.txt',4),3))
