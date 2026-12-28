#Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.

from functools import reduce  

Add = lambda a,b : a+b
def  main():

    Data = []
    Size = int(input("Enter your number of elements"))
    print("Enter Your number")
    Sum = 0
    for i in range(Size):
        no = int(input())
        Data.append(no)


    print("Your data is " , Data)

    Rdata = reduce( Add,Data)
    print("Addition of data is :",Rdata)

if __name__ == "__main__":
    main()
