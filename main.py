MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}
def get_money(drink_name):
    return MENU[drink_name]["cost"]

def get_drinks_ingredients(drink_name):
    return MENU[drink_name]["ingredients"]

available_drinks = "/".join(MENU.keys())
profit = 0
game_continues = True
while game_continues:
    user_choice = input(f"What would you like? ({available_drinks}): ")
    if user_choice == 'report':
        print(f"Water: {resources['water']}ml")
        print(f"Milk: {resources['milk']}ml")
        print(f"Coffee: {resources['coffee']}g")
        print(f"Money: ${profit}")
    elif user_choice == 'off':
        game_continues = False
    elif user_choice in MENU:
        drink_ingredients = get_drinks_ingredients(user_choice)
        can_make = True
        for thing in drink_ingredients:
            if drink_ingredients[thing] > resources[thing]:
                print(f"Sorry, there is not enough {thing}.")
                can_make = False
                break
        if not can_make:
            continue
        quarters = float(input("how many quarters?: ")) * 0.25
        dimes = float(input("how many dimes?: ")) * 0.10
        nickles = float(input("how many nickles?: ")) * 0.05
        pennies = float(input("how many pennies?: ")) * 0.01

        total = quarters + dimes + nickles + pennies

        cost = get_money(user_choice)

        if cost <= total:
            total -= cost
            profit += cost
            print(f"Here is your change ${total}")
            print(f"Here is your {user_choice} ☕️. Enjoy!")

            for thing in drink_ingredients:
                resources[thing] -= drink_ingredients[thing]
        else:
            print("Sorry, that's not enough money. Money refunded.")





