import threading
import time



x = 1

# First thread. We pass in one parameter
def thread1(param):
    global x
    while True:
        if(x> 1000):
            return
        x = x + 1
        print("This is thread 1. x is %d" % x)
        time.sleep(param)

# Second thread. We pass in two parameters
def thread2(param1, param2):
    global x
    
    while True:
        if(x> 1000):
            return
        x = x * 2
        print("This is thread 2. Param 2 is %d. x is %d" % (param2, x))
        time.sleep(param1)

# Create the first thread
th1 = threading.Thread(target = thread1, args = [1, ])
th1.start()
th2 = threading.Thread(target = thread2, args =  [2, 123])
th2.start()



'''
# The number to add.
# Change this for your experiment
n = 10000000

# Result variable
result = 0
flag = False

def thread1(count):
   
    global result

    x = 0
    for i in range(1, count + 1):
       
        x = x + i

        if(i == 10000000-500000):

            print('thread1')
        
        
    result = x
    print('x=')
    print(x)

def thread2():
    
    global result
    result = result * 3
    print('thread2')
    


th1 = threading.Thread(target = thread1, args=[n, ])
th2 = threading.Thread(target = thread2)

th1.start()
th2.start()

correct = n * (n + 1) / 2 * 3

print('      ')


print("Correct result is %d." % correct)

print('      ')


print("Final result is %d." % result)

if result == correct:
    print("CORRECT!")
else:
    print("WRONG!")

'''


