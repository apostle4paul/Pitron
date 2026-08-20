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

# for n in range(1,4):
#     if n==2:
#         break
#     print(n)

# for n in range(1,4):
#     if n==2:
#         continue
#     print(n)

# def myfunction(name):
#     print(f"hi {name}")
# myfunction("almaz")

# def rate_tax(price, rate=0.15):
#     return price+ price*rate
# print(rate_tax(100))

# def evenOrOdd(num):
#     if num%2==0:
#         return "the number is even"
#     else:
#         return "the nunmber is odd"

# print(evenOrOdd(10))
# print(evenOrOdd(15))


# totals=[]

# for p in [100, 250,400]:
#     totals.append(p*1.15)
# print(totals)

# cities= ["Addis Ababa", "Adama", "hawassa", "Bahirdar", "Mekelle"]

# print(cities[0])
# print(cities[-1])
# print(cities[2])
# print(cities[0:3])
# print(len(cities))

# for city in cities:
#     if city == "hawassa":
#         print(city)



# shopping=[ "bread", "milk", "eggs"]
# shopping.append("coffee")
# print(shopping)

# shopping.insert(1,"sugar")
# print(shopping)

# shopping.remove("milk")
# print(shopping)

# shopping.sort()
# print(shopping)

# print(shopping)


# set and dictionary

# customers={
#     "name": "almaz",
#     "balance": 1500,
#     "city": "addis ababa"
# }

# print(customers["name"])
# print(customers["balance"])

# customers["color"]="green"

# print(customers)

# a={1,2,3,4,5,6,7,8,9}
# b={7,8,9,0,1,2}
# print(a|b)
# print(a&b)
# print(a-b)

# numbers =[1,2,2,3,4,4,5,5]
# x = set(numbers)
# print(x)

# a={"abebe", "sara","dawit"}
# b={"dawit","hanna", "sara"}

# all_students=a.union(b)
# print(all_students)

# both_students=a.intersection(b)
# print(both_students)

# a_only=a.difference(b)
# print(a_only)

# b_only=b.difference(a)
# print(b_only)

# hanna_fav_food={"shiro","doro","tibis", "burgur"}
# eyuel_fav_food={"burgur","pizza", "tibs","kolo"}

# thier_fav_food= hanna_fav_food.union(eyuel_fav_food)
# print(thier_fav_food)

# common_fav_food=hanna_fav_food.intersection(eyuel_fav_food)
# print(common_fav_food)

# difference= hanna_fav_food.difference(eyuel_fav_food)
# print(difference)

