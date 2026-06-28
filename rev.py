#Strings : Groupor sequence of characters within double or triple quotes are called Strings.

a= "bhavya saxena"
# print(a[6])
# # space bhi apne aap m character h count hota h
# print(len(a))
# print(a.capitalize())
# print(a.upper())
# print(a.lower())
# print(a.count("a"))
#print(a.find("u")) #ans- -1
# print(a.title())
#print(a.split("a"))  #imp
#print(a.replace("b", "H"))

#Formatted Strings f /F

name = "Bhavya"
age = 23

#Hi! I am Bhavya, I am 23 years old
#print(f"Hi! I am {name}, I am {age} years old.")

#String Slicing: stringName[start: end: jump], Bydefault: start = 0, jump = 1
# end=len(string/list) #for positive jump
#String Slicing 

# name = "Aditya"
# print(name[0:7:2])
# print(name[:len(name)+1:2])
#print(name[-1::])
# last value + ya - ho th include nhi hogi th ek zyda hi lenge
# for negative jump
#start:len(string/list), jump = -1, end=0
#print(name[6:-1:-1])
# print(len(name))

#Palindrone number
# n=input("Enter number: ")
# if len(n)==0:
#     print("Not valid input")
# elif n==n[::-1]:
#      print("String is Palindrone")
# else:
#     print("String is not Palindrone")

#Split Method
#  mail = "adityakatyal45678@gmail.com"
# splitted = mail.split("@")
# print(splitted[0])

# card_no = "1234567890124567"
# #card_no = "************4567"
# a = card_no[-4::1]
# print(a)
# b=print("*" * (len(card_no)- len(a)) + a)

a= "https://www.instagram.com/theonewhomnobodywants_____/"
splitted = a.split("/")
print(splitted[3])





