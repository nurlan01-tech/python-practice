x = 5
#result = 3<x and x<4
#result = x%2==0 and x>3


#animals = "dog"
#result = animals[0]=="d" and len(animals) ==3

y = 5
#result = y ==4 or 7>y
#result = y ==4 or 7<y


#text  = "Nurlan"
#result = not(len(text) ==6)


#text = input("enter the your name:")
#result = ((len(text)) and (type(text)) ==str)

number1=int(input("number1:"))
number2=int(input("number2:"))
result = ((number1>0) and (number2>0)) and ((number1%2==0) and (number2 %2==0))


print(result)