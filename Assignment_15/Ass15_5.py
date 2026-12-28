#Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.
from functools import reduce
Maximum = lambda a,b : max(a,b)

def  main():

    Data = []
    Size = int(input("Enter your number of elements"))
    print("Enter Your number")
    for i in range(Size):
        no = int(input())
        Data.append(no)

    print(Data)

    Rdata = reduce(Maximum,Data)
    print(Rdata)

if __name__ == "__main__":
    main()
