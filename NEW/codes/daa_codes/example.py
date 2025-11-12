def fibo(n):
    a,b=0,1
    print(a,b,end=" ")
    for i in range(2,n):
        c=a+b
        print(c,end=" ")    
        a,b=b,c
 
num=int(input("Enter how many Fibonacci numbers you want: "))       
if num<=0:
    print("Please enter a positive number")
else:
    print("Fibonacci Series:")
    fibo(num)