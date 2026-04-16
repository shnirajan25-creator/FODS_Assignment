# Class to represent a Dish
class Dish:
    def __init__(self, dish_id, dish_name, ingredients, instructions):
        # Initialize dish attributes
        self.dish_id = dish_id
        self.dish_name = dish_name
        self.ingredients = ingredients  # Can be a comma-separated string
        self.instructions = instructions
    
    # Method to display dish details
    def display_dish(self):
        print(f"\nDish ID: {self.dish_id}")
        print(f"Dish Name: {self.dish_name}")
        print(f"Ingredients: {self.ingredients}")
        print(f"Instructions: {self.instructions}")


# Class to manage a collection of Dish objects
class Cookbook:
    def __init__(self):
        # Initialize an empty list to store dishes
        self.dishes = []
    
    # Method to add a dish to the cookbook
    def add_dish(self, dish):
        self.dishes.append(dish)
        print(f"Dish '{dish.dish_name}' has been added to the cookbook.")
    
    # Method to display all dishes
    def display_cookbook(self):
        if not self.dishes:
            print("\nThe cookbook is empty.")
        else:
            print("\n===== Cookbook Contents =====")
            for dish in self.dishes:
                dish.display_dish()


# Example usage
cookbook = Cookbook()

while True:
    print("\nOptions:")
    print("1. Add a new dish")
    print("2. Display all dishes")
    print("3. Exit")
    choice = input("Enter your choice (1/2/3): ")
    
    if choice == "1":
        dish_id = input("Enter Dish ID: ")
        dish_name = input("Enter Dish Name: ")
        ingredients = input("Enter Ingredients (comma-separated): ")
        instructions = input("Enter Instructions: ")
        
        # Create Dish object
        dish = Dish(dish_id, dish_name, ingredients, instructions)
        # Add to Cookbook
        cookbook.add_dish(dish)
    
    elif choice == "2":
        cookbook.display_cookbook()
    
    elif choice == "3":
        print("Exiting the program.")
        break
    
    else:
        print("Invalid choice! Please enter 1, 2, or 3.")