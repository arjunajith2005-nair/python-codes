def greatest(a ,b ,c):


    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    elif(c>a and c>b):
        return c
a=int(input("enter 1 number: "))
b=int(input("enter 2 number: "))
c=int(input("enter 3 number: "))
    

print(f"the greatest is : {greatest(a , b, c)}")



