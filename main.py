low=int(input("Enter the lower range: "))
high=int(input("Enter the upper range: "))

for i in range(low, high + 1):
    if i % 20 == 0:
        print("twist")
    elif i % 15 == 0:
        pass
    elif i % 5 == 0:
        print("fizz")
    elif i % 3 == 0:
        print("buzz")
    else:
        print(i)
    
