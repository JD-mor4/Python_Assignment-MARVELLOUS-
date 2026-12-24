#WAP Which accept one number and prints all even number till that number
def main():
    No = int(input("Enter your number"))
    for i in range(1,No+1):
        if(i % 2 != 0):
            print(i)

if __name__ == "__main__":
    main()