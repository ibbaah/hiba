# # a=int(input("enter the number"))
# # if a>=90:
# #     print("pass")
# # elif a>=80:
# #      print("just pass")
# # elif a>=60:
# #      print("b+")
# # elif a>=50:
# #      print("c+")
# # else:
# #      print("fail")


#     #   simple if

# # age=int(input("enter your age:"))
# # if age>=18:
# #     print("you are eligible to vote")

# #     # if else

# a=int(input("enter the number:"))
# if a%2==0:
#     print("the number is even")
# else:
#     print("the number is odd")


# a=7
# b=7
# if a==b:
#     print("same")
# else:
#     print("not same")

#      if elif else

# marks=int(input("enter your marks:"))
# if marks>=90 and marks<=100:
#     print("grade:A")
# elif marks>75 and marks<90:
#     print("grade B:")
# elif marks>50 and marks<80:
#     print("grade C")
# else:
#     print("grade F")


#     nested if

# username=input("enter username:")
# password=int(input("enter password:"))
# if username=="admin":
#   if password==1234:
#      print("login succesfull")
#   else:
#      print("incorrect password")
# else:
#    print("unknown usernane")


# tenthpass=input("have you passed 10th standard?(yes/no):")
# if tenthpass=="yes":
#  twelthpass=input("have you passed 12th standar?(yes/no):")
#  if twelthpass=="yes":
#   percentage=float(input("enter your 12th percentage:"))
#   if percentage>75:
#    print("eligible for engineering admission")
#   else:
#    print("eligible for general degree")
#  else:
#   print("complete 12th to proceed")
# else:
#  print("not eligible for admission")

# temp=int(input("enter body temperature"))
# if temp<=95 or temp>105:
#     print("abnormal reading")
# else:
#     if temp>=100.4:
#         print("fever dectucted")
#     else:
    
#     print("normal temperature")

# sum=0
# a=[1,2,3,4,5,6]
# for i in a:
#     sum=sum + 1
#     print(sum)


# a=[1,10]
# for a in range (1,11):
#  print(a)

# for i in range (2,21,2):
#     print(i)

# for i in range (1,21,2):
#     print(i)

# for i in range(1,11):
# print(i*i)

# for i in range(1,11):
#     print(f"5*{i}={5*i}")

# sum=0
# for i in range (1,101):
#     sum=sum+i
#     print(sum)


# for i in range (2,101,2):
#     print(i)

# sum=0
# for i in range (2,101,2):
#     sum=sum=i
#     print(i)

# sum=0
# for i in range(1,101,2):
#     sum=sum+i
#     print(i)

# text="education"
# vowels="aeiou"
# count=0
# for char in text:
#  if char in vowels:
#   count +=1
#   print ("vowel count:",count)

# # for i in range(10,0,-1):
# #     print(i)


# n=int(input("enter the size of list:"))
# list1=0
# for i in range(n):
#     item=(input("enter the element:"))
#     list1.append(item)
#     print(list1)


# l="python"
# for ch in l:
#     print(ch)

# for i in range (1,11):
#  print(i)

# for i in range(2,21,2):
#     print(i)

# for i in range(1,21,2):
#     print(i)

# sum=0

# a=[10,20,30,40,50]
# for i in a:
#  print(i)

# for i in range(1,11):
#     print(f"5*{i}={5*i}")

# l="python"
# for ch in l:
#     print(ch)

# for i in range(1,11):
#     print(i*i)


# for i in range(10,0,-1):
#     print(i)

# n=10
# mul=1
# for i in range(1,n+1):
#     mul=mul*i
# print(mul)


# a="programingabc"
# b="aeiou"
# count=0
# for i in a:
#     if i in b:
#         count=count+1
# print(count)

# a=[1,2,3,4,5,6,7,8,9]
# count=0
# for i in a:
#     if i%2==0:
#      count=count+1
# print(count)

# a=[1,1,2,3,4,5,-3,-5,-7]
# for i in a:
#   if i>=0:
#     print(i)


# for i in range(200,0,-1):
#     print(i)

# n=15
# for i in range(n,0,-1):
#     print(i)

# a=["apple","banana","cherry"]
# for i in a:
#     print(len(i))




# i=1
# while i<=10:
#     print(i)
#     i+=1

# i=1
# while i<=10:
#     print(i**2)
#     i+=1

# i=2
# while i<=20:
#     print(i)
#     i+=2

# text="python"
# i=0
# while i <len(text):
#     print(text[i])
#     i+=1

# i=10
# total=0
# while i <=10:
#     total +=i
#     i+=1
# print("sum:",total)

# fruits=["apple","banana","cherry"]
# i=0
# while i<len(fruits):
#     print(fruits[i])
#     i+=1

# text="education"
# vowels="aeiou"
# count=0
# i=0
# while i<len(text):
#     if text[i] in vowels:
#         count += 1
#     i += 1
# print("Vowel count:", count)

# string=input("enter a string:")
# char=input("enter a character to count:")
# i=0
# count=0
# while i<len(string):
#     if string[i]==char:
#         count +=1
#     i+=1   
#     print(f"'{char}' appears {count} times in the string 'string'")     

# string=input("enter a string:")
# i=0
# space_count=0
# while i<len(string):
#     if string[i]==" ":
#         space_count +=1
#     i+=1    
# print("Number of spaces :", space_count)


# temp=1234
# count=0
# if temp==0:
#     count=1
# else:
#     while temp>0:
#         temp=temp//10
#         count +=1
# print("Number of digits :", count)