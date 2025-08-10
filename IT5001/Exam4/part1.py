

def compareDNA_I(dna1, dna2):

    result = ""
    for i in range(len(dna1)):
        if(dna1[i] == dna2[i]):
            result += '*'
        else:
            result += '.'

    return result

def compareDNA_R(dna1, dna2):

    if(len(dna1) == 1 and len(dna2) ==1):

        if(dna1[0] == dna2[0]):

            return '*'

        else:

            return '.'

    else:

        if(dna1[0] == dna2[0]):

            return '*' + compareDNA_R(dna1[1:], dna2[1:])

        else:

            return '.' + compareDNA_R(dna1[1:], dna2[1:])


#You should not submit any test cases to Coursemology
print(compareDNA_I('AGTCATATAC','ACTCATGTAA'))

#print(compareDNA_R('AGTCATATAC','ACTCATGTAA'))
