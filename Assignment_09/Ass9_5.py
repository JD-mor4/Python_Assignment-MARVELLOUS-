#WAP which accepts one number and Checks whether it is divisible by 3 and 5

def Check():
   No = int(input("Enter Your Number"))

   if(No % 5 ==0 and No % 3 ==0):
          print("No Divisble by 3 and 5 both")

   elif(No % 3 ==0):
          print("Number is Divisible by 3")

   
   elif(No % 5 ==0):
       print("Number is Divisible by 5")

   
   else:
       print("Not Divisble by 3 and 5")

def main():
    
    Check()
if __name__ == "__main__":
    main()