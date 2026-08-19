# name="melekte paulos"
# age= str(21)
# educational_level="student"

# print(name , age , educational_level)
# print(name + age  + " " + educational_level)
# print(f"my name is {name} i'm {age} years old and my educational level is {educational_level}")

# print(len(name))
# print(name.upper())
# print(name.strip())
# print("a" in name)

# x=(input("what is your name?"))
# print("hello " + x)
# print(f"hello {x}")

# a= "a"
# b= "b"
# isequal= a==b
# print(isequal)

# a=1
# b=a
# print(a==b)

# name="Melekete paulos"

# if "a" in name:
#     print("there is a in the name")
# elif "b" in name:
#     print( " there is b in the name")
# elif "c" in name:
#     print("there is c in the name")
# else:
#     print("not found")

# name="abebe"
# grade= 10
# age=18
# test_score= 70

# if age>=18:
#     if test_score> 75:
#         print("passed the exam")
#     else:
#         print("failed the exam")
# else:
#     print("unable to drive")

# numbers=[2,5,3,7,6,8,9,0]
# for num in numbers:
#    print(num, end=" ")


# print(f"\n{numbers[0]}")


# for n in range(1,10):
#  if n==5:
#   break
# print(n)

# customer = [("almaz",1600), ("dawit",600), ("tigist",150)]

# for name, balance in customer:
#     if balance >= 1500:
#         tier = "premium"
#     elif 500 < balance < 1500:
#         tier = "standard"
#     else:
#         tier = "basic"
#     print(f"{name}: {tier} ({balance} ETB)")


# customer = [("almaz",1600), ("dawit",600), ("tigist",150)]

# for name, balance in customer:
#     if balance >= 1500:
#         tier = "premium"
#     elif balance >700 and balance< 1500:
#         tier = "standard"
#     else:
#         tier = "basic"
#     print(f"{name}: {tier} ({balance} ETB)")
bill=float(input("insert the total bill"))
tip_rate=float(input("what is the tip percentage you wanna give")) 
numberOfFriends=int(input("what is the number of friend?"))

tip= bill*(tip_rate/100)
totalBill= bill+ tip
per_person= totalBill/numberOfFriends

print(f"total bill including the tip is: ETB {totalBill}")
print(f"bill per person is: ETB{per_person}")