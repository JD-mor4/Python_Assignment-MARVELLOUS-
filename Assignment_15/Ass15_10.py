#Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.
Countt = lambda no : (no % 2 == 0)

def  main():
    Count =0 
    Data = []
    Size = int(input("Enter your number of elements"))
    print("Enter Your number")
    for i in range(Size):
        no = int(input())
        Data.append(no)

    print(Data)


    Fdata = list(filter(Countt,Data))
    print("even number are  : ",Fdata)

    Count = len(Fdata)
    print("Count of even number is  : ",Count)




if __name__ == "__main__":
    main()