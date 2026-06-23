# Create a lambda that checks whether a character is a vowel or consonant.

a=lambda x: "vowel" if x in ["a","e","i","o","u"] else "Consonant"
print(a("e"))