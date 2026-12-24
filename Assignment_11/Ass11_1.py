#WAP which accept one number and checks whether it is prime or not
def main():
    No = int(input("Enter your number"))
    Count = 0

    for i in range(1,No+1):
        if(No % i == 0):
            Count = Count+1

    if(Count == 2):
        print("Prime")
    else:
        print("Not Prime")
if __name__ == "__main__":
    main()
