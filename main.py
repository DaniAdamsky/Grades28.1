grade = int(input("input your grade:"))
if grade > 100 or grade < 0:
    print("your grade is invalid")
elif grade >= 80:
    print("very good")
elif grade >= 60:
    print("not bad")
elif grade >= 40:
    print("need more exercise")
else:
    print("bad")