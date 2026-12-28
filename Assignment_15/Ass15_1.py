#Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.

SquareList = lambda no : (no*no)

def main():
    Data=[]
    Size=int(input("Enter number of element: "))
    print("Please enter your data: ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    print(Data)

    Mdata = list(map(SquareList,Data))
    print("Square of numbers in list is ",Mdata)

if __name__ == "__main__":
    main()