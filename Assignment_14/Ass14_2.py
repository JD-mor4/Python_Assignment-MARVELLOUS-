#Write a lambda function which accepts one number and returns cube of that number.
Cube  = lambda No : No ** 3

def main():
    No = int(input("Enter your number"))
    ans= Cube(No)
    print(ans)
    Cube(No)

if __name__ == "__main__":
    main()
