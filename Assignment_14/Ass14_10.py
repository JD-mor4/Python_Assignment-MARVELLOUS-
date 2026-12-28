#Write a lambda function which accepts three numbers and returns largest number

Largest = lambda No1,No2,No3 : max(No1,No2,No3)

def main():
    No1 = int(input("Enter your first number"))
    No2 = int(input("Enter your second number"))
    No3 = int(input("Enter your third number"))

    Ans = Largest(No1,No2,No3)
    print("Largest number is",Ans)

if __name__ == "__main__":
    main()

