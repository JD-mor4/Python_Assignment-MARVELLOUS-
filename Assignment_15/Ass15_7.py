# Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.

Ch = lambda ch : len(ch) >= 5

def main():
    Data = []

    Size = int(input("Enter your string"))
    print("Enter string")
    for i in range(Size):
        ch = input()
        Data.append(ch)
        
    print(Data)
  
    Fdata = list(filter(Ch,Data))
    print("String length ",Fdata)

if __name__ == "__main__":
    main()
