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