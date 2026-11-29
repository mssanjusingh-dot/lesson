def add(a,y) : 
    return a+y

def subtract(a,y) : 
    return a-y

def multiply(a,y) : 
    return a*y

def divide(a,y) : 
    return a/y

print("plz select operation\n a.add\n b.subtract\n c.multiply\n d.divide")
choice=str(input("select \n a\n b \n c \n d"))
num1=int(input('please enter first number'))
num2=int(input('please enter second number'))

if choice == "a" : 
    print('the sum of',num1,num2,add(num1,num2))

elif choice == "b" : 
    print('the difference of',num1,num2,subtract(num1,num2))

elif choice == "c" : 
    print('the product of',num1,num2,multiply(num1,num2))

elif choice == "d" : 
    print('the quotient of',num1,num2,divide(num1,num2))

else :
    print("invalid choice")

