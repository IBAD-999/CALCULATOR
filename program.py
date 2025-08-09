# import random

# #creating Objects
# subjects = [
#     "Ibad",
#     "Ali",
#     "Ahmed",
#     "Sara",
#     "Fatima",
#     "Zainab",
#     "Hassan"
# ]

# actions = [
#     "is studying",
#     "is playing",
#     "is reading",
#     "is writing",
#     "is coding",
#     "is drawing",
#     "is running"
# ]


# place_or_things = [
#     "in the library",
#     "at the park",
#     "in the classroom",
#     "at home",
#     "in the lab",
#     "in the garden",
#     "at the gym"
# ]

# # starting the headline generation of loop
# while True:
#     subject = random.choice(subjects)  # Randomly select a subject
#     action = random.choice(actions)  # Randomly select an action
#     place_or_thing = random.choice(place_or_things)  # Randomly select a place or thing
#     headline = f"Breaking News: {subject}{action} {place_or_thing}!"  # Create the headline
#     print("\n" + headline)  # Print the generated headline
#     user_input = input("\n Do you want another line(yes/no):").strip().lower()
#     if user_input == "no":
#         break


#creating calculator that store history of calculations feature +,-,/,%
HISTORY_FILE = "calculation_histy.txt"
def show_history():
    file = open(HISTORY_FILE, "r")
    lines = file.readlines()
    if len(lines) == 0:
        print("No history found.")
    else:
        for line in reversed(lines):
            print(line.strip())
    file.close()
def clear_history():
    file = open(HISTORY_FILE, "w")
    file.close()
    print("History cleared.")
#save to history
def save_to_history(equation, result):
    file = open(HISTORY_FILE,'a')
    file.write(equation+"="+ str(result)+"\n")
    file.close()

def calculator(user_input):
    parts = user_input.split()
    if len(parts) != 3:
        print("Invalid input. Please enter in the format: 8 + 8")
        return
    
    num1 = float(parts[0])
    op = parts[1]
    num2 = float(parts[2])
    if op == "+":
        result = num1 + num2
    elif op == "-":
        result = num1 - num2
    elif op == "*":
        result = num1 * num2
    elif op == "/":
        if num2==0:
            print("Cant dive by zero because of infinity")
            return
        result = num1 / num2
    else:
        print("Invalid operator use only +,-,/,*")
        return
    if int(result) == result:
        result = int(result)
    print("Result: " ,result)
    save_to_history(user_input, result)

def main():
    print("---- simple call calculator (type history, clear or exsit)")
    while True:
        user_input = input("Enter calculation (+,-,*,/) or command: ")
        if user_input == 'exist':
            print("Goodbye")
            break
        elif user_input == "History":
            show_history()
        elif user_input == "Clear":
            clear_history()
        else:
            calculator(user_input)
        
main()

    


