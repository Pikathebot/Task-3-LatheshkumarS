# Import string constants and the cryptographically secure secrets module
import string, secrets

try:
    # Prompt the user for the password length
    n = int(input("Enter the length of the password:"))
    # Create a combined character pool containing letters, digits, and punctuation marks
    l = "".join([string.ascii_letters, string.digits, string.punctuation])
    
    # Enforce a minimum length of 15 characters according to modern security standards
    if n>=15:
        pwd = []
        # Loop to randomly select characters from the combined pool
        for i in range(n):
            pwd.append(secrets.choice(l))
        # Combine the selected characters into a string and display the generated password
        print("Password generated:","".join(pwd))
    else:
        # Error message if length requirement is not met
        print("Length should be minimum of 15")
# Catch non-integer inputs gracefully
except ValueError:
    print("Invalid number")