#WAP which accept one number and prints its factors
def main():
    No = int(input("Enter Your Number"))
    for i in range(1,No+1):
        if(No % i == 0):
            print(i)
        

if __name__ == "__main__":
    main()