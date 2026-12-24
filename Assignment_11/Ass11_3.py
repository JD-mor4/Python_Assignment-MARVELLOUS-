#WAP which accept one number and prints sum of digit
   
def main():
    No = int(input("enter your number"))
    
    Sum = 0
    
    while(No > 0):
        Digit= No % 10
        Sum = Sum+Digit
        No = No // 10
    
    print(Sum)

    

if __name__ == "__main__":
    main()

