import random
# Don't modify above this line
#_______________________________________

# Final Project - Homework Assignment

# Overall Task: Students print a nested block of integers and manipulate the code to skip certain numbers

# Prints a nested block of integers
def nested_num_block(x):
    
    print("This is the unmodified nested block")
    print("-------------------------------------------")
    
    for i in range(1, x+1):
        for j in range(1, x+1):            
            print(j," ",end="")
        print()
    print("-------------------------------------------")
        
# Prints a nested num block that skips numbers based on randomly generated number      
def skip_nums(num):

    rand_int = random.randint(1,num)
    print("The number", rand_int, "will be skipped")
    print("-------------------------------------------")
    
    modified_list = []
    
    for i in range(1,num+1):
        if i == rand_int:
           continue
        modified_list.append(i) 
        
    for i in modified_list:
        for j in modified_list:            
            print(j," ",end="")
        print()    
            
        
def main():
    num = int(input("Give me an integer greater than 10: "))        
    if num > 10:
        nested_num_block(num)
    else:
        num = int(input("That's not greater than 10! Give me an integer greater than 10: "))
    skip_nums(num)
    print("The end :)")
    
if __name__ == "__main__":
    main()