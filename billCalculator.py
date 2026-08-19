bill=float(input("insert the total bill:"))
tip_rate=float(input("what is the tip percentage you wanna give?")) 
numberOfFriends=int(input("what is the number of friend?"))

tip= bill*(tip_rate/100)
totalBill= bill+ tip
per_person= totalBill/numberOfFriends

print(f"total bill including the tip is: ETB {totalBill}")
print(f"bill per person is: ETB{per_person}")