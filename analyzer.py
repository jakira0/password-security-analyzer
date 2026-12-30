import string
import getpass
import math

def calculateEntropy(password):
    poolSize = 0

    if any(character.islower() for character in password):
        poolSize += 26
    if any(character.isupper() for character in password):
        poolSize += 26
    if any(character.isdigit() for character in password):
        poolSize += 10
    if any(character in string.punctuation for character in password):
        poolSize += 32

    if poolSize == 0:
        return 0

    entropy = len(password) * math.log2(poolSize)

    return round(entropy, 2)


def rateEntropy(entropy):
    if entropy < 28:
        return "Very Weak"
    elif entropy < 36:
        return "Weak"
    elif entropy < 60:
        return "Moderate"
    elif entropy < 80:
        return "Strong"
    else:
        return "Very Strong"



def analyze_password(password):

    hasUppercase = False
    hasLowercase = False
    hasNumber = False
    hasSpecialChar = False
    score = 0
    entropy = calculateEntropy(password)
    entropy_rating = rateEntropy(entropy)

    length = len(password)

    if length < 8:
        lengthSecurity = "Very weak"
    elif length < 12:
        lengthSecurity = "Weak"
    elif length < 16:
        lengthSecurity = "Moderate"
    elif length < 20:
        lengthSecurity = "Strong"
    else:
        lengthSecurity = "Very Strong"


    commonPasswords = [
        "password",
        "password123",
        "1234567890",
        "admin123",
        "qwerty123",
        "0987654321",
        "abcdefghi"
    ]

    if password.lower() in commonPasswords:
        commonPasswords = True
    else:
        commonPasswords = False


    # give points based on password length
    if length >= 20:
        score += 50
    elif length >= 16:
        score += 40
    elif length >= 12:
        score += 30
    elif length >= 8:
        score += 15

    # rewards points for different character types
    if hasUppercase:
        score += 10
    if hasLowercase:
        score += 10
    if hasNumber:
        score += 10
    if hasSpecialChar:
        score += 10

    # takes away points if user entered common password
    if commonPasswords:
        score -= 40
    else:
        score += 10


    # keeps score betwen 0 and 100
    if score < 0:
        score = 0

    if score > 100:
        score = 100


    # Give users password recommendations
    recommendations = []

    if length < 12:
        recommendations.append("Use at least 12 characters.")
    if not hasUppercase:
        recommendations.append("Add an uppercase letter.")
    if not hasLowercase:
        recommendations.append("Add an lowercase letter.")
    if not hasNumber:
        recommendations.append("Add a number.")
    if not hasSpecialChar:
        recommendations.append("Add a special character.")
    if commonPasswords:
        recommendations.append("Avoid commonly used passwords.")


    for character in password:

        if character.isupper():
            hasUppercase = True

        if character.islower():
            hasLowercase = True

        if character.isdigit():
            hasNumber = True

        if character in string.punctuation:
            hasSpecialChar = True


    print("\nPassword Analysis")
    print("Length:", length)
    print("Length Security:", lengthSecurity)
    print("Uppercase:", hasUppercase)
    print("Lowercase:", hasLowercase)
    print("Numbers:", hasNumber)
    print("Special Characters:", hasSpecialChar)
    print("Common Password:", commonPasswords)
    print("Security Score:", score, "/ 100")
    print("Estimated Entropy:", entropy, "bits")
    print("Entropy Rating:", entropy_rating)


    print("\nRecommendations:")

    if len(recommendations) == 0:
        print("Your password meets all basic checks!")
    else:
        for recommendation in recommendations:
            print("-", recommendation)

    return score

if __name__ == "__main__":
    password = getpass.getpass("Enter a password: ")
    analyze_password(password)