print("half pyramid pattern of stars(*):")
n=int(input("enter a number of rowz"))
for i in range(n):
    for j in range(i+1):        
        print("*",end="")
    print()
for i in range(n//2):
    for j in range(i+1):        
        print("*",end="")
    print()