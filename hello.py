# ask user for their name
name = input("whats your name? ")

#remove whitespace from str
name = name.strip()

#capitalize user name
name = name.capitalize()  or name.title()

# say hello to user
print(f"hello, {name} " ) 

 