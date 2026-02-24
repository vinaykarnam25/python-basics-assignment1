# Number System Utility Functions

def factorial(n):
    result = 1
    for i in range(1, n+1):
        result *= i
    return result

def is_prime(n):
    if n <= 1: return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0: return False
    return True

def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a+b
    return a

def sum_of_digits(n): return sum(int(d) for d in str(abs(n)))

def reverse_number(n): return int(str(n)[::-1])

def is_armstrong(n):
    power = len(str(n))
    return sum(int(d)**power for d in str(n)) == n

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def lcm(a, b): return abs(a*b)//gcd(a,b)

def is_perfect(n):
    return sum(i for i in range(1,n) if n%i==0)==n

try:
    while True:
        print("\n--- NUMBER SYSTEM MENU ---")
        print("1.Factorial 2.Prime 3.Fibonacci 4.SumDigits 5.Reverse")
        print("6.Armstrong 7.GCD 8.LCM 9.Perfect 10.Exit")

        ch=int(input("Enter choice: "))
        if ch==10: break

        if ch in [1,2,3,4,5,6,9]:
            n=int(input("Enter number: "))

        if ch==1: print("Factorial:",factorial(n))
        elif ch==2: print("Prime:",is_prime(n))
        elif ch==3: print("Fibonacci:",fibonacci(n))
        elif ch==4: print("Sum of digits:",sum_of_digits(n))
        elif ch==5: print("Reversed:",reverse_number(n))
        elif ch==6: print("Armstrong:",is_armstrong(n))
        elif ch==9: print("Perfect:",is_perfect(n))
        elif ch==7:
            a=int(input("Enter first: "))
            b=int(input("Enter second: "))
            print("GCD:",gcd(a,b))
        elif ch==8:
            a=int(input("Enter first: "))
            b=int(input("Enter second: "))
            print("LCM:",lcm(a,b))
        else:
            print("Invalid choice")

except ValueError:
    print("Invalid numeric input.")