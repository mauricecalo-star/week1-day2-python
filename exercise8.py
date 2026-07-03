user_name = input("What is your name? ")
my_name = "Simon"  # Use your name here

if user_name.lower() == my_name.lower():  # .lower() keeps it case-insensitive
    print("Hey, we have the same name!")
else:
    print(f"Nice to meet you, {user_name}.")
