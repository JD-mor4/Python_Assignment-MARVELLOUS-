#Write a lambda function which accepts one number and returns square of that number.
Square = lambda No : No * No

def main():
    No = int(input("Enter your number"))
    ans= Square(No)
    print(ans)
    Square(No)

if __name__ == "__main__":
    main()
