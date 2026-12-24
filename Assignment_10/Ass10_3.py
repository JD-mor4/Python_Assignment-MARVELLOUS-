#WAP Which accept one number and prints factorial of that number
 
def main():
    No = 5
    fact = 1

    for i in range (1,No+1):
        fact=fact*i
    print("Fact is :", fact)
if __name__ == "__main__":
    main()