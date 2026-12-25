#WAP which accepts length and width of rectangle and prints area

def Area(len,wid):
    Result = 0
    Result = len * wid
    return Result
def main():

    No1 = int(input("enter length"))
    No2 = int(input("enter width"))

    Ans=Area(No1,No2)
    print(Ans)
    
if __name__ == "__main__":
    main()
   