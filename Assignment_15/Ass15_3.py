#Write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers.

CheckOdd = lambda no : (no %2 != 0)
def  main():

    Data = []
    Size = int(input("Enter your number of elements"))
    print("Enter Your number")
    for i in range(Size):
        no = int(input())
        Data.append(no)

    print(Data)

    Fdata = list(filter(CheckOdd,Data))
    print(Fdata)

if __name__ == "__main__":
    main()