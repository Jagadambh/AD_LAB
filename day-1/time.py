h1 = int(input("Enter first hours: "))
m1 = int(input("Enter first minutes: "))
s1 = int(input("Enter first seconds: "))

h2 = int(input("Enter second hours: "))
m2 = int(input("Enter second minutes: "))
s2 = int(input("Enter second seconds: "))

s = s1 + s2
m = m1 + m2 + s // 60
h = h1 + h2 + m // 60

s = s % 60
m = m % 60

print("Total time:", h, "hours", m, "minutes", s, "seconds")
