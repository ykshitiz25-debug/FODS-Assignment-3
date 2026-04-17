'''
Program: Cookbook Management System
Description: This program defines two classes - Dish and Cookbook.
The Dish class stores details of a single dish (dish_id, dish_name,
ingredients, instructions). The Cookbook class manages a collection of
Dish objects and provides methods to add, list, and find dishes by name.
'''


class Dish:
    '''Represents a single dish with its recipe details.'''

    def __init__(self, dish_id, dish_name, ingredients, instructions):
        '''Initialize dish with id, name, ingredients, and cooking instructions.'''
        self.dish_id = dish_id
        self.dish_name = dish_name
        self.ingredients = ingredients
        self.instructions = instructions

    def __str__(self):
        '''Return a readable string representation of the dish.'''
        return f"ID: {self.dish_id}, Name: {self.dish_name}"

    def display_full(self):
        '''Display complete details of this dish.'''
        print(f"\n--- {self.dish_name} ---")
        print(f"ID:           {self.dish_id}")
        print(f"Ingredients:  {self.ingredients}")
        print(f"Instructions: {self.instructions}")


class Cookbook:
    '''Manages a collection of Dish objects.'''

    def __init__(self):
        '''Initialize an empty cookbook.'''
        self.dishes = []

    def add_dish(self, dish):
        '''Add a Dish object to the cookbook.'''
        self.dishes.append(dish)
        print(f"Dish '{dish.dish_name}' added to cookbook.")

    def list_dishes(self):
        '''Display a summary list of all dishes in the cookbook.'''
        print("\n=== All Dishes in Cookbook ===")
        if not self.dishes:
            print("No dishes available.")
        for dish in self.dishes:
            print(dish)  # Uses Dish.__str__

    def find_dish(self, name):
        '''Search for a dish by name (case-insensitive). Returns the Dish or None.'''
        for dish in self.dishes:
            if dish.dish_name.lower() == name.lower():
                return dish
        return None


# --- Main Program ---

# Create a cookbook instance
cookbook = Cookbook()

# Add sample dishes to the cookbook
d1 = Dish(1, "Pasta", "Pasta, Sauce, Cheese", "Boil pasta, then add sauce and cheese.")
d2 = Dish(2, "Salad", "Lettuce, Tomato, Cucumber", "Wash and mix all vegetables together.")
d3 = Dish(3, "Dal Bhat", "Rice, Lentils, Vegetables", "Cook rice and lentils separately, serve together.")

cookbook.add_dish(d1)
cookbook.add_dish(d2)
cookbook.add_dish(d3)

# List all dishes
cookbook.list_dishes()

# Demonstrate searching for a dish by name
search_name = input("\nEnter dish name to search: ")
result = cookbook.find_dish(search_name)

if result:
    print("Dish found!")
    result.display_full()
else:
    print(f"Dish '{search_name}' not found in the cookbook.")
