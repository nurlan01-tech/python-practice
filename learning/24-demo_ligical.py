number = float(input("enter the a number:"))
kontrol = (number>0) and (number<100)
print(f"the probability that the entered number is between 0 and 100: {kontrol}")

number = int(input("enter the a number:"))
kontrol = (number%2==0) and (number>0)
print(f"the probability that the number you entered is even and positive:{kontrol}")

username = "nurlangasimzade"
user_password= "12345"

user = input("enter the your username:")
password = input("enter the your password:")
kontrol = (user==username ) and (user_password==password)
print(f"probability of succesful user login: {kontrol}")

x = int(input("1.enter the number:"))
y = int(input("2.enter the number:"))
z = int(input("3.enter the number:"))

kontrolX=(x>y) and (x>z)
print(f"x is the largest number:{kontrolX}")
kontrolY=(y>x) and (y>z)
print(f"y is the largest number:{kontrolY}")
kontrolZ=(z>x) and (z>y)
print(f"z is the largest number:{kontrolZ}")


vize1 =float(input("1.vize points:"))
vize2=float(input("2.vize points:"))
final=float(input("final points:"))
average = (((vize1 + vize2)/2)*0.6) +(final*0.4)
interrupted_passed = (average>=50 )or (final>=70)
print(f"average points: {average} and passed probability:{interrupted_passed} ")

name = input("enter the your name:")
weight = float(input("enter the your weight:"))
height = float(input("enter the your height:"))

index = ((weight) / (height **2))

weak = (0<index) and (index<=18)
normal = (19<index) and (index<=25)
weightly = (26<index) and (index<=30)
obez = (31<index) and (index<=35)
print(f"body mass index:{index} and your weight assessment is weak:{weak}")
print(f"body mass index:{index} and your weight assessment is normal:{normal}")
print(f"body mass index:{index} and your weight assessment is weightly:{weightly}")
print(f"body mass index:{index} and your weight assessment is obez:{obez}")

