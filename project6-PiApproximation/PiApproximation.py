#PiApproximation

"""
This program prompts the user for an error tolerance to the pi approximation
then iot calculates the pi aproximation within that error tolerance.
"""


error = float(input("Input error tolerance: "))

print("\nNumber of Terms\t\t\tPi Approximation")


pi = 3.14159265358979
pi_approx = 0
count = 1
sign = 1 #This variable flips between 1 and -1 every iteration of the loop

while abs(pi_approx - pi) > error: #This while loop will run until the pi approximation is whithin the error tolerance
    pi_approx += 4 * sign / ((2 * count) - 1)
    print(f"{count}\t\t\t\t\t\t{pi_approx:.6f}")
    sign *= -1
    count += 1


print(f"\nAfter {count - 1} terms, pi is approximately {pi_approx:.6f}.")
print(f"Our error is {abs(pi_approx - pi):.6f} which is less than or equal to {error:.6f}.")
