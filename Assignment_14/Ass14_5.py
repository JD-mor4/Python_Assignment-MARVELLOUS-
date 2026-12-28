#Write a lambda function which accepts one number and returns True if number is even otherwise False.

CheckEven = lambda No : (No % 2  == 0)

def main():


    No = int(input("Enter your number"))
    Result = CheckEven(No)


    if Result == True :
        print("Your number is Even")
    else:
        print("It is Odd")

    print(Result)


if __name__ == "__main__":
    main()
