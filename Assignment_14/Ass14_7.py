#Write a lambda function which accepts one number and returns True if divisible by 5.

Divisible = lambda No : (No % 5 == 0)

def main():

    No = int(input("Enter your number"))
    Result = Divisible(No)


    if Result == True :
        print("Your number is divisble by 5")
    else:
        print("Your number is not divisble by 5")

    print(Result)

if __name__ == "__main__":
    main()