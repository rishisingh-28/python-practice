print("Choose your beverage from below:")
print("1.Tea")
print("2.Coffee")

num1=int(input("enter a number"))
if num1==1:
    print("Tea:")
    print("1.Ginger Tea")
    print("2.black Tea")
    print("3.green Tea")
    
    option1=int(input("Choose one of the option:"))
    if option1==1:
        print("Ginger Tea")
    elif option1==2:
        print("black Tea")
    elif option1==3:
        print("green Tea")
    else:
        print("Invalid Option")
elif num1==2:
    print("Coffee:")
    print("1.Black Cofee")
    print("2.Cold Coffee")
    print("3.Hot Coffee")

    option2=int(input("Choose one of the options:"))
    if option2==1:
        print("Black Coffee")
    elif option2==2:
        print("Cold Coffee")
    elif option2==3:
        print("Hot Coffee")
    else:
        print("Invalid Option")
else:
    print("Invalid Number")