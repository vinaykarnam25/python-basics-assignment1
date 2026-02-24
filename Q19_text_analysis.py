# Text Analysis Functions

def count_words(text): return len(text.split())

def count_vowels(text):
    return sum(1 for ch in text.lower() if ch in "aeiou")

def count_consonants(text):
    return sum(1 for ch in text.lower() if ch.isalpha() and ch not in "aeiou")

def reverse_text(text): return text[::-1]

def is_palindrome(text):
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]

def remove_vowels(text):
    return ''.join(ch for ch in text if ch.lower() not in "aeiou")

def word_frequency(text):
    words = text.lower().split()
    freq = {}
    for w in words:
        freq[w] = freq.get(w, 0) + 1
    return freq

def longest_word(text):
    words = text.split()
    return max(words, key=len) if words else ""

try:
    user_text = input("Enter text: ")

    print("\n--- TEXT ANALYSIS ---")
    print("Words:", count_words(user_text))
    print("Vowels:", count_vowels(user_text))
    print("Consonants:", count_consonants(user_text))
    print("Reversed:", reverse_text(user_text))
    print("Palindrome:", "Yes" if is_palindrome(user_text) else "No")
    print("Without vowels:", remove_vowels(user_text))

    lw = longest_word(user_text)
    print(f"Longest word: {lw} ({len(lw)} letters)")

    print("Word Frequency:", word_frequency(user_text))

except Exception:
    print("Error processing text.")