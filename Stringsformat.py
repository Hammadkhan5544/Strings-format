# Enter your friend's name to deliver a text to your friend
a = input("Enter your friend's name: ")
b = "Hey {}, I like you so much. Accept this gift."
c = b.format(a)
print(c)

print(f"Hey {a}, I like you so much. Accept this gift.")