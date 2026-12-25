#WAP which acepts one number and checks whether it is perfect nember or not

def main():
    No = int(input("Enter Your number: "))
    Sum=0

    for i in range(1,No):
        if(No % i == 0):
            Sum = Sum+i
    if(No > 0 and Sum == No):
        print("Perfect Number")
    else:
        print("Not Perfect Number")
if __name__ == "__main__":
    main()