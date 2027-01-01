# Import the random library
import random

# Init the HockeyStick class
class HockeyStick:
    # Init the variables with some defaults
    def __init__(self, length, flex, weight, curve="P92", kick_point="low"):
        self.length=length
        self.flex=flex
        self.curve=curve
        self.weight=weight
        self.kick_point=kick_point

    def slap_shot(self):
        """
            Determines the output of a slap shot and prints it

            Args: None
            Returns: None
        """
        # 1% chance your stick breaks during a slapshot
        if random.randint(1, 100)==random.randint(1, 100):
            # Broken stick
            print(f"Oh no :/ Your {self.curve} {self.kick_point} kick hockey stick broke!")
        # 5% chance you shoot someone in the leg
        elif random.randint(1, 20)==random.randint(1, 20):
            # New tatto acquired
            print("Ouch! You shot someone on the leg -_-")
        # 10% chance you score a goal with a clapper
        elif random.randint(1, 10)==random.randint(1, 10):
            # You scored a goal!
            print("Goal!")
        # Most of the time, the goalie blocks your shot
        else:
            # Tell the user the goalie blocked your shot
            print("The goalie blocked your shot.")


    def get_specs(self):
        """
            Prints the hockey stick specs with --verbose

            Args: None
            Returns: None
        """
        # Prints the hockey stick specs verbosely
        print(f"You have a {self.weight} gram {self.length} inch {self.flex} flex {self.kick_point} kick hockey stick with a {self.curve} curve.")

    def guess_price(self):
        """
            Attempts to guess the price of the hockey stick, 99% accuracy

            Args: None
            Returns: None
        """
        # Too light, easy to break, very expensive
        if self.weight<330:
            print("Is your wallet ok?")
        # Light but east to break, and expensive
        elif self.weight<360:
            print("Expensive and easy to break sticks!")
        # Best price to performance ration for everyone
        elif self.weight<400:
            print("Mid-High end stick with great price to performance ratio!")
        # Budget sticks
        elif self.weight<450:
            print("Low end stick with an excellent price tag")
        # Outdated sticks
        else:
            print("Please get a new stick")
