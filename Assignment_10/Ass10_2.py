#WAP which accepts one number and prints sum of first N natural Numbers 
def main():
    Sum = 0
    No = int(input("Enter your number"))

    for i in range(0,No+1):
        Sum=Sum+i
    print("Sum is: ",Sum)
  

if __name__ == "__main__":
    main()