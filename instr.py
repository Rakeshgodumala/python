# x = 20
# y = 40
# print(x+y)
# x = 20
# y = 40
# print(x+y)

# x1,y1 = eval(input()),eval(input())
# x1,y1 = eval(input()),eval(input())
# distance = ((x2 - x1)**2+(y2-y1)**2)**(1/2)
# print("Distance between two points is",distance)

# x1, y1 = float(input("Enter x1: ")), float(input("Enter y1: "))
# x2, y2 = float(input("Enter x2: ")), float(input("Enter y2: "))
# distance = ((x2 - x1)**2 + (y2 - y1)**2)**0.5
# print("Distance between two points is", distance)

import random
def main():
    n = int(input("please enter the no. of random number to be hold: "))
    outfile = open("randomNumbers.txt","w")
    for i in range(n):
        outfile.write(str(random.randint(1, 500)))
    outfile.write('')
    outfile.close()
    infile = open("randomNumbers.txt", "r")
    for i in range(n):
        ran = infile.read()
        print(ran,end=' ')
    infile.close()
main()
