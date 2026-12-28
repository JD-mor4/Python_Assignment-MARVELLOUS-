#Write a lambda function which accepts two numbers and returns multiplication.

Mul = lambda No1,No2 : No1 * No2

def main():
    No1 = int(input("Enter First number"))
    No2 = int(input("Enter Second number"))

    Ans = Mul(No1,No2)
    print("Multiplication is :",Ans)

if __name__ == "__main__":
    main()