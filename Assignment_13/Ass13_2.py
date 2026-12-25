#WAP which accepts radius of circle and prints arear of circle

def Area(Radius,PI=3.14):
    Result = 0
    Result = Radius*Radius*PI
    return Result
def main():

    No1 = int(input("enter Radius"))

    Ans=Area(Radius = No1)
    print(Ans)
    
if __name__ == "__main__":
    main()
