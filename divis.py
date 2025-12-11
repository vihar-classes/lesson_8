number1 = int(input("first num: "))
number2 = int(input("second num:"))

if number1 % number2 == 0:
    print(number1, "is divisible by", number2)
    sum = number1 / number2
    print("Infact, the answer is " + str(sum))
else:
    print(number1, "is NOT divisible by", number2)
