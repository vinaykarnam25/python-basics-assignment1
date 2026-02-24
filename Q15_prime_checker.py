# Prime Number Checker
# Checks if a number is prime and lists primes in a range

def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

try:
    number = int(input("Enter a number: "))

    if is_prime(number):
        print(f"{number} is a PRIME number")
    else:
        print(f"{number} is NOT a prime number")

    start = int(input("Enter start range: "))
    end = int(input("Enter end range: "))

    primes = []
    for n in range(start, end + 1):
        if is_prime(n):
            primes.append(str(n))

    print("Prime numbers:", ", ".join(primes))

except ValueError:
    print("Invalid input! Enter integers only.")