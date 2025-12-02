num = float(input("Enter a number: "))

if num < 0:
    print("Square root of a negative number is not real.")
else:
    guess = num / 2
    for i in range(20):      # Newton's method
        guess = (guess + num / guess) / 2

    print("The square root of", num, "is", guess)
