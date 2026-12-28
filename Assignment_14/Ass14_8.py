#Write a lambda function which accepts two numbers and returns addition.

Add = lambda No1,No2 : No1 + No2

def main():
    No1 = int(input("Enter First number"))
    No2 = int(input("Enter Second number"))

    Ans = Add(No1,No2)
    print("Addition is :",Ans)

if __name__ == "__main__":
    main()