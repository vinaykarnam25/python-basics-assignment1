# String Analysis Tool
# Performs multiple operations on a user-entered sentence

try:
    user_sentence = input("Enter a sentence: ")

    words_list = user_sentence.split()

    print("\n--- STRING ANALYSIS ---")
    print("Original Sentence        :", user_sentence)
    print("Characters (with spaces) :", len(user_sentence))
    print("Characters (no spaces)   :", len(user_sentence.replace(" ", "")))
    print("Total Words              :", len(words_list))
    print("UPPERCASE                :", user_sentence.upper())
    print("lowercase                :", user_sentence.lower())
    print("Title Case               :", user_sentence.title())

    if len(words_list) > 0:
        print("First Word               :", words_list[0])
        print("Last Word                :", words_list[-1])

    print("Reversed Sentence        :", user_sentence[::-1])

except Exception:
    print("Unexpected error occurred while processing text.")