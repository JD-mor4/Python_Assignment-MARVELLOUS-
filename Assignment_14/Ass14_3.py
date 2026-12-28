#Write a lambda function which accepts two numbers and returns maximum number.

Maximum = lambda No1 , No2 : max(No1,No2)

def main():
    No1 = int(input("Enter your first number"))
    No2 = int(input("Enter your second number"))

    ans= Maximum(No1,No2)
    print(ans)
    print("Maximum number is :",ans)
    

if __name__ == "__main__":
    main()


