import re
from zxcvbn import zxcvbn

# PASSWORD CHECK
password = input("Enter your password: ")

result = zxcvbn(password)

print("\nPassword Analysis")
print("-----------------")

print("Length:", len(password))

if re.search("[A-Z]", password):
    print("Uppercase: Yes")
else:
    print("Uppercase: No")

if re.search("[a-z]", password):
    print("Lowercase: Yes")
else:
    print("Lowercase: No")

if re.search("[0-9]", password):
    print("Numbers: Yes")
else:
    print("Numbers: No")

if re.search("[!@#$%^&*]", password):
    print("Special Characters: Yes")
else:
    print("Special Characters: No")

print("\nStrength Score:", result['score'])
print("Estimated Crack Time:", result['crack_times_display']['offline_fast_hashing_1e10_per_second'])


# WORDLIST GENERATOR
print("\n--- Custom Wordlist Generator ---")

name = input("Enter your name: ")
birth = input("Enter birth year: ")
pet = input("Enter pet name (or anything): ")

wordlist = [
name+"123",
name+"@123",
name+birth,
name+"@"+birth,
pet+"123",
pet+birth,
name+pet,
name+"2024",
name+"@2024"
]

file = open("wordlist.txt","w")

for word in wordlist:
    file.write(word+"\n")

file.close()

print("Wordlist generated successfully!")
