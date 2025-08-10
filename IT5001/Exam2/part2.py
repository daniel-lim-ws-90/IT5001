# cannot use list comprehension
'''
cannot use the followings:
encode(), decode(), replace(), partition(), rpartition(),
split(), rsplit(), translate(), map(), count(),
find(), join(), rfind(), rsplit(), rstrip(), strip(),
sort(), sorted(), pop()
'''

f1 = ['INFP','INFP','ENTP','ENFJ','INFP','ENFJ']
m1 = ['INFP','INTP','ENFJ','ISFJ','INFP','INFP']

def getMin(a,b):

    if(a < b):
        return a
    else:
        return b
    
def maxAnyCombGoodMatch(f1,m1):

    female_dict = {}
    male_dict = {}

    counter = 0

    for i in range(len(f1)):

        if(female_dict.get(f1[i]) == None):
            female_dict[f1[i]] = 1
        else:
            female_dict[f1[i]] += 1

    for i in range(len(m1)):

        if(male_dict.get(m1[i]) == None):
            male_dict[m1[i]] = 1
        else:
            male_dict[m1[i]] += 1

    for key, value in male_dict.items():

        #print(key)
        #print(value)

        if(female_dict.get(key) != None):
            #print(key)
            #print(value)
            counter += getMin(value, female_dict[key])

    return counter

# Please comment or delete your test cases before submission
print(maxAnyCombGoodMatch(f1,m1))


