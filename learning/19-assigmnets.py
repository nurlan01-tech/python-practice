#x =5 
#y =3
#z=1


x,y,z = 5,4.6,3
#x,y = y,x

#x =x+5
#x+=5

#y//=2
#**=2
#z**=x

numbers = 2,3,4,5,6,7,8,9
#print(numbers)
#print(x,y,z) 
x,*y,z = numbers
print(x,y,z)
print(y)
print(y[0])