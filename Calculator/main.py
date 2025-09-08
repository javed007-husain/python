def get_number(type):
    value = input(type)
    if "." in value:
        return float(value)
    else:
        return int(value)

while True:
    try:
        A = get_number("Enter the first number : ")
        B = get_number("Enter the second number : ")
        break  
    except:
        print("Please enter a numeric number : ")


O = input("Enter operator : ")
match O:
    case "+":
        print(f"The result is : {A + B}")
    case "-":
        print(f"The result is : {A - B}")
    case "*":
        print(f"The result is : {A * B}")
    case "/":
        print(f"The result is : {A / B}")
    case "//":
        print(f"The result is : {A // B}")
    case "%":
        print(f"The result is : {A % B}")
    case _:
        print("Please enter a valid operator")
