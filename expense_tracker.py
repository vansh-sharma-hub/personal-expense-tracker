import matplotlib.pyplot as plt
l={}
name=input("enter your name")
def expense():
    type=input("enter the type of expense")
    amt=float(input("enter the amount of expense"))
    if type in l:
        l[type]+=amt
    else:
        l[type]=amt
    c=input("do you want to add expense y/n")
    if c=='y':
        expense()
    else:
        pass
expense()
for type,amt in l.items():
    print(type,"expense is",amt)
total=sum(l.values())
print("total expense is",total)
plt.bar(l.keys(), l.values())
plt.xlabel("Expense Type")
plt.ylabel("Amount")
plt.title("Expense Tracker")
plt.show()