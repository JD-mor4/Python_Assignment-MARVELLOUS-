# Write a lambda function using reduce() which accepts a list of numbers and returns the minimum element.

from functools import reduce
Minimum = lambda a,b : min(a,b)

def  main():

    Data = []
    Size = int(input("Enter your number of elements"))
    print("Enter Your number")
    for i in range(Size):
        no = int(input())
        Data.append(no)

    print(Data)

    Rdata = reduce(Minimum,Data)
    print(Rdata)

if __name__ == "__main__":
    main()