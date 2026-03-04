from coffee import CoffeeBrand

def main():
    coffees = seed_coffee()
    quantity_kg = get_quantity_kg()
    chosen_coffee = get_coffee(coffees)
    total_cost = chosen_coffee.calculate_total_cost(quantity_kg)
    display_receipt(chosen_coffee, total_cost)


def display_receipt(coffee, total_cost):
    print(f"\n---Receipt---")
    print(f"Coffee: {coffee.display_info()}")
    print(f"Total Cost: ${total_cost:,.2f}")


def seed_coffee():
    c1 = CoffeeBrand()
    c2 = CoffeeBrand("Death Wish", "New York, United States", "Robusta", 44.09)
    c3 = CoffeeBrand("Lavazza Super Crema", "Turin, Italy", "Arabica/Robusta Blend", 28.50)
    c4 = CoffeeBrand("Blue Bottle Coffee", "California, United States", "Arabica", 52.30)
    c5 = CoffeeBrand("Illy Classico", "Trieste, Italy", "Arabica", 46.80)

    return [c1, c2, c3, c4, c5]


def get_coffee(coffees):
    while True:
        try:
            i_list = []
            i = 1
            for c in coffees:
                print(f"{i}. {c.display_info()}")
                i_list.append(i)
                i+= 1

            chosen_coffee_num = int(input("Please Enter The Number Of The Coffee From Above: "))
            if chosen_coffee_num not in i_list:
                raise ValueError

            return coffees[chosen_coffee_num - 1]

        except ValueError:
            print("\nPlease Enter A Valid Choice")


def get_quantity_kg():
    while True:
        try:
            return float(input("Enter the amount of coffee in kilograms: "))
        except ValueError:
            print("Please enter a float value")

if __name__ == "__main__":
    main()