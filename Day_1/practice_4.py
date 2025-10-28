radius=int(input("Enter the radius: "))
def circle(radius):
    for y in range(-radius, radius + 1):
        for x in range(-radius, radius + 1):
            if x*x + y*y >= (radius-1)**2 and x*x + y*y <= (radius+1)**2:
                print("*", end="")
            else:
                print(" ", end="")
        print()
circle(radius)   


n=int(input("Enter the number of rows : "))
def Rhombus(n):
    for i in range(1, n+1):
        for j in range(1, n-i+1):
            print(" ", end="")
        for j in range(1, n+1):
            print("*", end="")
        print()
Rhombus(n)
