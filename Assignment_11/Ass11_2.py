#WAP which accept one number and prints count of digits in that number
def main():
    No = int(input("enter your number"))
    count = 0

    if(No== 0):
        count = 1
    else:
        while(No != 0):
            No = No // 10

            count= count + 1
    print(count)


if __name__ == "__main__":
    main()

