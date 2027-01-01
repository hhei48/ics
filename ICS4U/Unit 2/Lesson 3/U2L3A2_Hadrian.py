# Import the random library
import random

# Init the Fruit class
class Fruit:
    def __init__(self, name, color, size, shape, taste):
        # Init the variables
        self.name=name.lower()
        self.color=color
        self.size=size
        self.shape=shape
        self.taste=taste

    def eat(self):
        """
        Attempts to eat the fruit

        Args: None
        Returns: None
        """
        # Bitter
        if self.taste=="Bitter":
            print("Ew! It's bitter >_<")
        # Sour taste
        elif self.taste=="Sour":
            print(f"This {self.name} has gone bad. Trash it.")
        # Everything else is edible
        else:
            print("Yums :)")

    def throw(self):
        """
        Attempts to throw the fruit into a trash can after you ate it

        Args: None
        Returns: None
        """
        # 10% chance it lands in the trashcan
        if random.randint(1, 10)==random.randint(1, 10):
            print(f"Your {self.name} landed in the trashcan!")
        # Most of the time you miss
        else:
            print(f"Your {self.name} landed on the floor, please pick it up.")

# Apple subclass
class Apple(Fruit):
    def __init__(self, name, color, size, shape, taste):
        # Inherit the Fruit variables
        super().__init__(name, color, size, shape, taste)

# Banana subclass
class Banana(Fruit):
    def __init__(self, name, color, size, shape, taste):
        # Inherit the Fruit variables
        super().__init__(name, color, size, shape, taste)

# BananaPeel subclass
class BananaPeel(Fruit):
    def __init__(self, name, color, size, shape, taste):
        # Inherit the Fruit variables
        super().__init__(name, color, size, shape, taste)

    def throw(self):
        """
        Throws a banana peel like it's Mario Kart

        Args: None
        Returns: None
        """
        # Kart slipped!
        print(f"You slipped a kart with a {self.name}!")

# Cherry subclass
class Cherry(Fruit):

    def __init__(self, name, color, size, shape, taste):
        # Inherit the Fruit variables
        super().__init__(name, color, size, shape, taste)

# Definitely not a fruit
class DonerKebab(Fruit):
    def __init__(self, name, color, size, shape, taste):
        # Inherit the Fruit variables
        super().__init__(name, color, size, shape, taste)

    def eat(self):
        """
        Tell the user a Kebab is not a fruit

        Args: None
        Returns: None
        """
        # Expose the fake fruit
        print(f"This is NOT a fruit. It is a {self.name}.")

# 5 Fruit instances, 1 fake Fruit instance
pear=Fruit(
    "Pear",
    "Green",
    "Medium",
    "Long sphere",
    "Refreshing"
)
apple=Apple(
    "Apple",
    "Red",
    "Medium",
    "Round",
    "Sour"
)
banana=Banana(
    "Banana",
    "Yellow",
    "Medium",
    "Curved cylinder",
    "Creamy"
)
banana_peel=BananaPeel(
    "Banana Peel",
    "Yellow with a smile",
    "Small",
    "Cone with legs",
    "Bitter"
)
cherry=Cherry(
    "Cherry",
    "Red",
    "Small",
    "Round",
    "Sweet"
)
kebab=DonerKebab(
    "Doner Kebab",
    "Reddish brown",
    "Big",
    "Cylinder",
    "Savory"
)

# Test the methods
pear.throw()
apple.eat()
banana_peel.throw()
kebab.eat()
