#WAP which accepts marks and display grade
def main():
    Name = input("Enter name: ")
    Marks= float(input("Enter Marks: "))

    if(Marks >=75):
        print("Distinction")

    elif(Marks >= 60):
        print("First Class")

    elif(Marks >= 50):
        print("Second Class")

    elif(Marks < 50):
        print("Fail")
    


if __name__ == "__main__":
    main()