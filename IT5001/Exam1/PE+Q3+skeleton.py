
from pprint import pprint


print("Part 3")
NODinAMonth = (31,28,31,30,31,30,31,31,30,31,30,31)

def doy(month,day):

    counterDays = 0
    
    for i in range(month -1):

        counterDays += NODinAMonth[i]

    counterDays += day
        
    
    return counterDays

print(doy(12,30))

travelDates = (('Amy',2,14), ('Bill',2,24),('Cid',1,2),('David',2,27),
               ('Ed',1,31),('Frank',3,28),('Gary',3,11),('Ian',1,31))

def listLOA(rd,month,day):

    loaList = []
    currentDay = doy(month,day)
    

    for i in range(len(rd)):

        travelDay = doy(rd[i][1],rd[i][2])

        

        if( travelDay <= currentDay and currentDay < travelDay + 15 ):
            loaList.append(rd[i])

        
    
    loaList.sort(key=lambda tup: tup[0])

    return loaList


def firstBestMeetingDate(rd,month):
    
    monthDays = NODinAMonth[month-1]

        
    absentee = len(listLOA(rd,month,0))
    
    
    goodDate = [1,absentee]

    
    for i in range(monthDays):
        
        if( len(listLOA(rd,month,i)) < absentee):
            
            absentee = len(listLOA(rd,month,i))
            goodDate[0] = i
            goodDate[1] = absentee
    
    goodDate[1] = len(rd)-absentee
    
    return tuple(goodDate)
    
print(listLOA(travelDates,2,26))
print(listLOA(travelDates,2,27))    
print(listLOA(travelDates,2,28))
print(listLOA(travelDates,3,1))

print(firstBestMeetingDate(travelDates,1))
print(firstBestMeetingDate(travelDates,2))
print(firstBestMeetingDate(travelDates,3))
