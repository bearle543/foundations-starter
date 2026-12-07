import random
# Don't modify above this line
_______________________________________

# Final Project - Classwork 

# Overall Task: Students will get user input and print it in a fancy way

# Get use input
def modify_input():
   
    lastnamelen = int((input("How many letters are in your last name?: ")))
    first = name[lastnamelen +2:]
    last = name[:lastnamelen]
    
    pass
    
# Print out fancy string
def fancy_print():
    
    
    print(f"{j*i:4d}", end="")
    
    pass
    
def main():
    
    
    name = str(input("What is your last name, first name?: "))
    lastnamelen = int((input("How many letters are in your last name?: ")))
    modify_input()
    fancy_print()
    

print(first, last)
    
    pass
    
if __name__ == "__main__":
    main()