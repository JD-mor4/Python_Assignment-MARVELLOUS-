#Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers.

CheckEven = lambda no : (no %2 == 0)
def  main():

    Data = []
    Size = int(input("Enter your number of elements"))
    print("Enter Your number")
    for i in range(Size):
        no = int(input())
        Data.append(no)

    print(Data)

    Fdata = list(filter(CheckEven,Data))
    print(Fdata)

if __name__ == "__main__":
    main()
