# Palindrome Checker
# Checks whether a word or number reads same forward and backward

try:
    user_input = input("Enter word or number: ")
    reversed_text = user_input[::-1]

    print("Original :", user_input)
    print("Reversed :", reversed_text)

    if user_input.lower() == reversed_text.lower():
        print("Result : PALINDROME")
    else:
        print("Result : NOT PALINDROME")

except Exception:
    print("Unexpected error occurred.")