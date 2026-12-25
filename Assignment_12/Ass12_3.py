#WAP which accept two numbers and print additiom subtraction multiplication and Dividon

def main():
    No1 = int(input("Enter First Number: "))
    No2 = int(input("Enter Second Number: "))

    Ans = No1 + No2
    print(Ans)

    Ans = No1 - No2
    print(Ans)

    Ans = No1 * No2
    print(Ans)

    Ans = No1 / No2
    print(Ans)


if __name__ == "__main__":
    main()