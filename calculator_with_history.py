HISTORY_FILE = "history.txt"

def show_history():
    try:
        with open(HISTORY_FILE, 'r') as file:
            lines = file.readlines()
        if len(lines) == 0:
            print("NO history found.")
        else:
            for line in reversed(lines):
                print(line.strip())
    except FileNotFoundError:
        print("NO history found.")

def clear_history():
    with open(HISTORY_FILE, 'w'):
        pass
    print("History cleared.")

def save_to_history(equation, result):
    with open(HISTORY_FILE, 'a') as file:
        file.write(equation + "=" + str(result) + "\n")

def parse_input(user_input):
    user_input = user_input.replace(" ", "")
    for op in ['+', '-', '*', '/']:
        if op in user_input:
            parts = user_input.split(op)
            if len(parts) == 2:
                return parts[0], op, parts[1]
    return None

def calculate(user_input):
    parsed = parse_input(user_input)
    if not parsed:
        print("Invalid input. Please enter a valid equation (e.g. 8+8 or 8 + 8):")
        return

    num1, op, num2 = parsed
    try:
        num1 = float(num1)
        num2 = float(num2)
    except ValueError:
        print("Invalid numbers. Please enter valid numbers.")
        return

    if op == '+':
        result = num1 + num2
    elif op == '-':
        result = num1 - num2
    elif op == '*':
        result = num1 * num2
    elif op == '/':
        if num2 == 0:
            print("You cannot divide by zero.")
            return
        result = num1 / num2
    else:
        print("Invalid operator, only use (+, -, *, /):")
        return

    if int(result) == result:
        result = int(result)
    print("Result:", result)
    save_to_history(user_input, result)

def main():
    print('----- Simple calculator (type history, clear, exit)')   
    while True:
        user_input = input("Enter calculation (+ - * /) or command (history, clear, exit): ")
        if user_input.lower() == "exit":
            print("Goodbye")
            break
        elif user_input.lower() == "history":
            show_history()
        elif user_input.lower() == "clear":
            clear_history()
        else:
            calculate(user_input)

main()






        

