#Write a lambda function which accepts two numbers and returns minimum number.

Minimum = lambda No1 , No2 : min(No1,No2)

def main():
    No1 = int(input("Enter your first number"))
    No2 = int(input("Enter your second number"))

    ans= Minimum(No1,No2)
    print("Minimum number is :",ans)
    Minimum(No1,No2)
    

if __name__ == "__main__":
    main()
