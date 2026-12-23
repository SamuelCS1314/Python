def calculo(number1, number2):
    sum = number1 + number2
    minus = number1 - number2
    times = number1 * number2
    divise = number1 / number2
    return print("Sum: " + sum + " Minus: " + minus + " Times: " + times + " Division: " + divise)


print("Chose two number")
numero1 = int(input("Insert a number: "))
numero2 = int(input("Insert another number: "))
calculo(numero1, numero2)
