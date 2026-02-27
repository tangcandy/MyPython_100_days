import time
import random
from operator import truediv

# for i in range(100):
#     print("holle world")
#     time.sleep(1)

anwser =random.randrange(0,100)

counter = 0

while True:
    counter += 1
    num = int(input('Enter a number: '))
    if num < anwser:
        print("小一点")
    elif num > anwser:
        print("大一点")
    else:
        print("猜对了")
        break
print(f'你一共猜了{counter}次');
