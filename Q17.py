#17.Write a python program using function to find the sum of odd series andevenseries
#Odd series: 12/ 1! +32/ 3! + 52/ 5!+……n
#Even series: 22/ 2! + 42/ 4! + 62/ 6!+……n
import math

n = int(input("Enter num: "))

odd_sum = 0
even_sum = 0

i = 1
while i <= n:
    if i % 2 == 1:  # odd
        odd_sum += (i * 10 + 2) / math.factorial(i)
    else:  # even
        even_sum += (i * 10 + 2) / math.factorial(i)
    i += 1

print("Odd Series Sum =", odd_sum)
print("Even Series Sum =", even_sum)

