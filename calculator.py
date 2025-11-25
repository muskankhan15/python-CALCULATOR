while True:
    print("""
    1. addition
    2. subtraction
    3. multiplication
    4. exit
    """) 
    choice = input("enter your choice")
    if choice == "1" :
       num1 = float(input("enter number 1: "))
       num2 = float(input("enter number 2: "))
       print("addition is: ", num1 + num2 )
    elif choice == "2" :
       num1 = float(input("enter number 1: "))
       num2 = float(input("enter number 2: "))
       print("subtraction is: ", num1 - num2 )
    elif choice == "3" :
       num1 = float(input("enter number 1: "))
       num2 = float(input("enter number 2: "))
       print("multiplication is: ", num1 * num2 )
    else : 
        choice == "4" 
        print("exit")
        break
