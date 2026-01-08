print("*********************Mini Calculator******************")

num1 = float(input('Enter First Number Here:'))
num1 = float(input('Enter Second Number Here:'))

print("Press 1 for Addition \nPress 2 for Substraction \nPress 3 for Multiplication \nPress 4 for Division \nPress 5 for Modulos  ")

choice = int(input("Enter your choice from 1 to 5:"))
if choice == 1:
    print("The Addition of given to number is", num1 + num2)
elif choice == 2:
    print("The Substraction of given to number is",num1 - num2)
elif choice == 3:
    print("The Multiplication of given to number is", num1 * num2)
elif choice == 4:
    print("The Division of given to number is",num1 / num2)
elif choice == 5:
    print("The Modulos of given to number is",num1 % num2)
else:
    print("Invalid Input")