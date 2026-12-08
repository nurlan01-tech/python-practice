"""
name = input("your names:")
age= int(input("your age:"))
study = input("education level:")


if (21<=age) :
    if  (study == "highschool" or study=="school", study == "universty"):
       print("You can be police officer...")
    else:
        print("Your education level is not suitable you can't be a pollice officer...")  
else:
    print("Your age is not suitable you can't be a pollice officer...")
"""
"""
exam1 = float(input("1.exam point:"))
exam2 = float(input("2.exam point:"))
final = float(input("final point:"))

average = (exam1 +exam2+final)/3
if (0<average) and (average<=25):
    print(f"your average{average} and your average point: 0")

elif (25<average) and (average<=45):
     print(f"your average{average} and your average point: 1")

elif (45<average) and (average<=55):
     print(f"your average{average} and your average point: 2")

elif (55<average) and (average<=70):
     print(f"your average{average} and your average point: 3")     

if (70<average) and (average<=85):
     print(f"your average{average} and your average point: 4")

if (85<average) and (average<=100):
     print(f"your average{average} and your average point: 5")    
else:
     print("Your enter the mistke point...")           
"""
"""
day= int(input("How many days hae you been using your refigerator:"))

if day<= 365:
    print("You are entitled to first care...")
elif   (day>365)  and (day<365*2):
    print("You are entitled to second care...")
elif   (day>365*2)  and (day<365*3):
    print("You are entitled to third care...")  
else:
    print("your maintenance entitlement day is over...")    
"""

import datetime

history = input("When did you buy the refigerator(1999/6/8):")
history= history.split("/")
"""
print(history)
print(history[0])
print(history[1])
print(history[2])
"""
used_time = datetime.datetime(int(history[0]),int(history[1]),int(history[2]))
present_tense = datetime.datetime.now()

bill = (present_tense - used_time)

day = bill.days
print(day)

if day <=365:
    print("You are entitled to first care...")
  