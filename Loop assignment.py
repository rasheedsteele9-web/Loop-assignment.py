items = ["Taco", "Burrito", "Nachos", "Soft Drink"]
prices = [3.49, 5.99, 4.29, 1.99]
order_list = []
total_due = 0.0

def print_menu():
    print()
    print("Taco Palace Menu")
    print("1. " + items[0])
    print("2. " + items[1])
    print("3. " + items[2])
    print("4. " + items[3])
    print("5. Quit")
    print()

def get_item_and_price(option_number):
    index = option_number - 1
    return items[index], prices[index]

def join_with_and(words):
    if len(words) == 0:
        return ""
    if len(words) == 1:
        return words[0]
    return ", ".join(words[:-1]) + " and " + words[-1]

print("Welcome to Taco Palace, please view the menu below and enter the number that represents your selection.")

done = False
while not done:
    print_menu()
    user_input = input("Enter 1-4 to order, or 5 to quit: ")
    print()
    if not user_input.isdigit():
        print("Please enter a number from the menu (1-5).")
        continue
    selection = int(user_input)
    if selection == 5:
        done = True
    elif 1 <= selection <= 4:
        name, price = get_item_and_price(selection)
        print("You have selected", name)
        total_due = total_due + price
        order_list.append(name)
    else:
        print("Please enter a valid option (1-5).")

print()
if len(order_list) == 0:
    print("You did not order anything. Your total is $0.00")
else:
    summary = join_with_and(order_list)
    print("You ordered " + summary + ". Your total is $" + format(total_due, ".2f"))