class Dog:
    # Class variable
    species = "Canine"

    def __init__(self, breed, color):
        # Instance variables
        self.breed = breed
        self.color = color

    def display(self):
        print(f"Species: {Dog.species}")
        print(f"Breed: {self.breed}")
        print(f"Color: {self.color}")
        print()

# Creating two dog objects with different breeds
dog1 = Dog("Labrador", "Yellow")
dog2 = Dog("German Shepherd", "Black and Tan")

# Displaying their details
dog1.display()
dog2.display()