#Membership Operator(is , in)
#1. in
#2. is
# statement = "Hi I am Bhavya.I am an engineer"

# print("Bhavya" in statement)

# a=5
# b=5

# print(a == b)
# print(a is b)

# l=[1,2,3]
# l1=[1,2,3]
# hetrogenous values jisme multiple values hoti 
#hai wh memory allocation same nhi show krti h
# print(l == l1)
# print(l is l1)
# print(l is not l1)
# is operator is identity/membership operator
# is not is ka hi chota bhai hota h

# for i in range (1,15,2):
#     print(i)

# for i in range (15,1,-2):
#     print(i)

#in operator example
# b = "engineer"
# state = f'Hi I am Bhavya, I am {b}'
# print("engineer" in state)



#1 The system needs to check a guest's name and determine if they can enter the VIP Lounge.

# The Rules:

# If the guest's name is on the vip_list, print: "Welcome to the VIP Lounge!"

# If the guest's name is not on the list, print: "Standard entry only."

# vip_list =['Aryan', 'Abhishek', 'Arun', 'Varun']

# guest_name= str(input('Enter guest name: '))

# if guest_name in vip_list:
#     print("Welcome to the VIP Lounge!")
# else:
#     print("Standard entry only")

#2 mail input   check format @ .com
# user= str(input('Enter user email: '))
# if "@" and ".com" in user:
#     print(True)
# else:
#     print(False)


#3 list of common passwords by user input and check weather it is common password or unique:
# list_passwords=["12abc","abc098","1010"]
# password = str(input('Enter your password: '))
# if password in list_passwords:
#     print("Common password")
# else:
#     print("Unique password")

# table of 5
# a=int(input('Enter the value a :'))
# b=int(input('Enter the value b :'))
# for i in range(1,b+1):
#     print(i*a)

# i=1
# while i<=10:
#     print(i*5)
    # i+=1

# break - stops the condition
# continue - skips the condition
# pass - does nothing

#Prime number checking

# n=int(input('Enter number: '))
# is_prime=True
# for i in range(2,n):
#     if n%i == 0:
#      is_prime=False
#      break
# if n>1 and is_prime:
#     print(f"{n} is a prime number")
# else:
#     print(f"{n} is not a prime number")

#1 Table by using while-loop
# n=int(input("Enter number: "))
# i=1
# while i<=10:
#     print(i*n)
#     i+=1

#2 Power of 2
# n=int(input("Enter number in range 0 to 10: "))
# i=n
# if n>10:
#     print("Range is out 0 to 10")
# else:    
#     while i>=0:
#       print(2**i)
#       i-=1

    
#3
# n=int(input("Enter number: "))
# i=1
# sum=0
# while i<=n:
#     sum+=i
#     i+=1
# print(sum)    

#4
# n=int(input("Enter number: "))
# i=1
# sum=0
# while i<=n:
#     if i%2==0:
#         sum+=i
#     i+=1
# print(sum)

#5
# n=int(input("Enter number: "))
# while n>0:
#     print(n//2)
#     n//=2

# count = 1
# while count <= 5:
#     print("The count is:", count)
#     count+=1



#Banking System Stimulation
#Task 1: Balance Check
#Task 2: Deposite Money
#Task 3: Exit...

# is_running = True #user machine ke andhr h?
# balance=1000
# while is_running == True:
#         print("-----Welcome to Bhavya's Bank----")
#         print("1. Check Balance:")
#         print("2. Deposite Money:")
#         print("3. Credit:")
#         print("4. Exit:")

#         option = input("Enter your option (1-4): ")
      
#         if option == "1":
#                 print("Your balance",balance)

#         elif option == "2":
#                 amnt = int(input("Enter the amount you want to deposite: "))
#                 balance += amnt
#                 print(amnt, "Deposited successfully!!!")

#         elif option == "4":
#                 print("Thank you for using our services...")
#                 is_running = False 

#         elif option == "3":
#                 amnt = int(input("Enter the amount you want to credit: "))
              
#                 if amnt<=balance:
#                          print(amnt,"Credited successfully!!!")
#                          balance -= amnt
#                 else:
#                         print("Insufficient balance")

                
#         else:
#             print("Invalid option!!!!", "\n")
        
           



# end(f"Depositted {amnt} successfully!!!!")
#         print(amnt, "Depositted successfully!!!!", "\n")

#     elif option == "3":
#         amnt = int(input("Enter the amount you want to deduct: "))
#         if amnt > balance:
#             print("Insufficient funds!")
#         else:
#             balance -= amnt
#             history.append(f"Credited {amnt} successfully!!!!")


is_running = True
balance = 1000
history = []

while is_running == True:
    print("<------------Welcome to Aditya Bank------------>")
    print("1. Check Balance")
    print("2. Deposti Money")
    print("3. Credit Money")
    print("4. Transaction History")
    print("3. Exit")
    option = input("Enter your option (1-3): ")

    if option == "1":
        history.append(f"Checked balance and it was: {balance}")
        print("Your balance", balance, "\n")

    elif option == "2":
        amnt = int(input("Enter the amount you want to deposit: "))
        balance += amnt
        history.app     
        print(amnt, "has been credited successfully.....")

    elif option == "4":
        print("Transaction History!!!!!")

        if len(history) == 0:
            print("No transaction has been made yeet!!!")

        else:
            for i in history:
                print(i)

    elif option == "5":
        print("Thank you for using our services.........") 
        is_running = False
    
    else:
        print("Invalid option!!!!", "\n")