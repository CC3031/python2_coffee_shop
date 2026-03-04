from dataclasses import dataclass

@dataclass
class CoffeeBrand:
    brand_name : str = "Unknown Brand"
    origin : str = "Unknown Origin"
    coffee_type : str = "Arabica"
    price_per_kg : float = 10.0

    def display_info(self):
        return f"{self.brand_name} - {self.coffee_type} - ${self.price_per_kg:,.2f}"

    def calculate_total_cost(self, quantity_kg):
        return self.price_per_kg * quantity_kg