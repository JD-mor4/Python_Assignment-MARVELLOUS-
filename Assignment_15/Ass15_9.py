# Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.
from functools import reduce
Divisible = lambda a,b : a*b

def  main():

    Data = []
    Size = int(input("Enter your number of elements"))
    print("Enter Your number")
    for i in range(Size):
        no = int(input())
        Data.append(no)

    print(Data)


    Fdata = reduce(Divisible,Data)
    print("Product of the list is : ",Fdata)


if __name__ == "__main__":
    main()