#WAP which accept one character and checks whther it is vowel or consonant

def main():
    ch = input("Enter Your Character")

    if ch in "AaEeIiOoUu":
        print("Character is Vowel")
    else:
        print("Consonant")

if __name__ == "__main__":
    main()
  