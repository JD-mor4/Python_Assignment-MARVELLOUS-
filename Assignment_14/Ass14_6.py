#Write a lambda function which accepts one number and returns True if number is odd otherwise False.
CheckOdd = lambda No : (No % 2  != 0)

def main():

    No = int(input("Enter your number"))
    Result = CheckOdd(No)

    if Result == True :
        print("Your number is Odd")
    else:
        print("It is Even")

    print(Result)


if __name__ == "__main__":
    main()
