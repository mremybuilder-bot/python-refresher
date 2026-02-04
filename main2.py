#take an integer input from a user.
#£50,£20,£10,£5,£1.
n=int(input("enter the amount you want to pay"))
bill50=n//50
print(f"the number of £50 bills needed is {bill50}")
remainingamount=n%50
bill20=remainingamount//20
print(f"the number of £20 bills needed is {bill20}")
remainingamount=remainingamount%20
bill10=remainingamount//10
print(f"the number of £10 bills needed is {bill10}")
remainingamount=remainingamount%10
bill5=remainingamount//5
print(f"the number of £5 bills needed is {bill5}")
remainingamount=remainingamount%5
bill1=remainingamount//1
print(f"the number of £1 bills needed is {bill1}")
remainingamount=remainingamount%1