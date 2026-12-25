#WAP which accept one number and checks whether it Palindrome or not
def main():
    No = input("Enter Your String")

    if(No == No[::-1]):
        print("It is Palidrome")
    else:
        print("It is Not Palindrome")

if __name__ == "__main__":
    main()
