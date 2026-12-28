# Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.
Divisible = lambda no : no % 3 == 0 and no % 5 == 0

def  main():

    Data = []
    Size = int(input("Enter your number of elements"))
    print("Enter Your number")
    for i in range(Size):
        no = int(input())
        Data.append(no)

    print(Data)


    Fdata = list(filter(Divisible,Data))
    print("Divisible by 3 and 5 both : ",Fdata)


if __name__ == "__main__":
    main()