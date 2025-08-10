d1 = {'D': 'W', '1': 'W', 'Z': 'W', 'C': 'T', '3': 'T', 'F': 'T', '0': '.', '2': '.', '4': '.', 'B': '^', '+': '^', ';': '^', 'Q': 'E', '7': 'E', '8': 'E', 'X': 'M', 'P': 'M', '!': 'M', '(': ':', ')': ':', '9': ':', '*': ' ', '|': ' ', '#': ' '}
d2 = {'C': 'W', '3': 'W', 'F': 'W', '0': 'T', '2': 'T', '4': 'T', 'B': '.', '+': '.', ';': '.', 'Q': '^', '7': '^', '8': '^', 'D': 'E', '1': 'E', 'Z': 'E', '(': 'M', ')': 'M', '9': 'M', '*': ':', '|': ':', '#': ':', 'X': ' ', 'P': ' ', '!': ' '}


def decipher_message(msg,guide):
    
    copymsg = ''
    
    for i in range(len(msg)):

      
        if(guide.get(msg[i]) != None):
            
            copymsg += (guide.get(msg[i]))

        else:

            copymsg += msg[i]
    
    
    return copymsg


      
def decode_map(mapfile,ddict,outfile):


    open(outfile, "w").close()

    g = open(outfile, "a")
    

    with open(mapfile,'r') as f:
        
        for a_line in f:

            stringLine = a_line

            translateString = decipher_message(stringLine,ddict)

            g.writelines([translateString])

            
            
    
    f.close()
    g.close()


def pattern_matching(picture):

    arraypart = ['.T.','TTT','.T.']
        
        

    for i in range(len(picture)-len(arraypart)):

        for j in range(len(picture[i])-len(arraypart[0])):

            accum = 0

            for k in range(len(arraypart)):

                for l in range (len(arraypart[k])):

                    if (arraypart[k][l] == picture[i+k][j+l]):
                        
                        if(k==0 and l==1):
                            
                            accum += 1
                        
                        if(k==1):
                            
                            accum +=1
                        
                        if(k==2 and l == 1):
                            
                            accum += 1
                            

            
            if(accum == 5):

                return (i+1,j+1)


    


def find_treasure(mapfile):

     picture = []

    
     with open(mapfile,'r') as f:
        
        for a_line in f:

            picture.append(a_line)
    
     return pattern_matching(picture)
