from turtle import *

def drawSquare(l):
    fd(l)
    rt(-90)
    fd(l)
    rt(-90)
    fd(l)
    rt(-90)
    fd(l)


def drawRegPoly(l,n):
    for x in range(n-1):
        fd(l)
        rt(-360/n)
    fd(l)


def drawFlower(l,p,n):

     for y in range(n):
         
         for x in range(p):
            fd(l)
            rt(-360/p)
         rt((360/n))
        
         

def drawSpiral(lineLen):
    
    start = lineLen
    
    while start > 0:
        fd(start)
        rt(90)
        start = start-5


def normalStar():

    for x in range(12):
        fd(200)
        rt(150)

        

def star(size):
    if size <= 10:
        return
    else:
        for i in range(5):

            fd(size)
            star(size/3)
            rt(216)
  
def drawMultiTriangle(l,n):

    for x in range(n):
        fd((x+1)*(l/n))
        rt(-120)
        fd((x+1)*l/n)
        rt(-120)
        fd((x+1)*l/n)
        rt(-120)    



def rotateMultiTriangle(l):

    for x in range(3):
            fd(l)
            rt(-120)
            fd(l)
            rt(-120)
            fd(l)


def checkBurgerPrice(order):

    price = 0

    for i in range(len(order)):
        if(order[i] == 'B'):
            price = price + 0.5
        elif(order[i] == 'C'):
            price = price + 0.8
        elif(order[i] == 'P'):
            price = price + 1.5
        elif(order[i] == 'V'):
            price = price + 0.7
        elif(order[i] == 'O'):
            price = price + 0.4
        elif(order[i] == 'M'):
            price = price + 0.9
        else:
            price = price
        
    return price


def getPrice(order):

    
        if(order == 'B'):
            return 0.5
        elif(order == 'C'):
            return 0.8
        elif(order == 'P'):
            return 1.5
        elif(order == 'V'):
            return 0.7
        elif(order == 'O'):
            return 0.4
        elif(order == 'M'):
            return 0.9
        else:
            return 0
        

def checkBurgerPriceRecursive(order):

    if(len(order)==1):
        return getPrice(order)
    else:
        return getPrice(order[0]) + checkBurgerPriceRecursive(order[1 :])
        

#print(checkBurgerPriceRecursive("BPVBPVCB"))

#drawRegPoly(100,7)

star(100)
        

    
   
      
        
        



