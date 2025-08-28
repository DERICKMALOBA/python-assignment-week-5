"""
Assignment: Object-Oriented Programming in Python
1. Design Your Own Class with Inheritance
2. Polymorphism Challenge
"""

# ==================== ASSIGNMENT 1: DESIGN YOUR OWN CLASS ====================

class Superhero:
    """A class representing a superhero with unique powers and attributes."""
    
    def __init__(self, name, secret_identity, powers, energy_level=100, is_hero=True):
        """Constructor to initialize superhero attributes."""
        self.name = name
        self.secret_identity = secret_identity
        self.powers = powers if isinstance(powers, list) else [powers]
        self.energy_level = energy_level
        self.is_hero = is_hero
        self.missions_completed = 0
    
    def use_power(self, power_index=0):
        """Use a specific power, consuming energy."""
        if self.energy_level <= 0:
            return f"{self.name} is too exhausted to use powers!"
        
        if power_index < len(self.powers):
            power = self.powers[power_index]
            self.energy_level -= 10
            return f"{self.name} uses {power}! Energy level: {self.energy_level}"
        else:
            return "Power not available!"
    
    def complete_mission(self, difficulty="medium"):
        """Complete a mission and gain energy based on difficulty."""
        difficulty_bonus = {
            "easy": 10,
            "medium": 20,
            "hard": 30
        }
        
        energy_gain = difficulty_bonus.get(difficulty, 15)
        self.energy_level = min(100, self.energy_level + energy_gain)
        self.missions_completed += 1
        return f"Mission completed! Energy restored to {self.energy_level}"
    
    def describe(self):
        """Return a description of the superhero."""
        alignment = "Hero" if self.is_hero else "Villain"
        return f"{self.name} ({self.secret_identity}) - {alignment}. Powers: {', '.join(self.powers)}. Missions: {self.missions_completed}"

# Inheritance Layer - Specialized Superhero Types
class TechHero(Superhero):
    """A superhero who uses technology and gadgets."""
    
    def __init__(self, name, secret_identity, powers, gadgets, energy_level=100):
        super().__init__(name, secret_identity, powers, energy_level)
        self.gadgets = gadgets
        self.battery_level = 100
    
    def use_gadget(self, gadget_name):
        """Use a specific gadget."""
        if gadget_name in self.gadgets:
            self.battery_level -= 15
            if self.battery_level <= 0:
                return "Gadget battery depleted! Need to recharge."
            return f"{self.name} uses {gadget_name}! Battery: {self.battery_level}%"
        return "Gadget not available!"
    
    def recharge(self):
        """Recharge all gadgets."""
        self.battery_level = 100
        return "Gadgets fully recharged!"
    
    def describe(self):  # Method overriding - polymorphism
        description = super().describe()
        return f"{description} | Gadgets: {', '.join(self.gadgets)} | Battery: {self.battery_level}%"

class MysticHero(Superhero):
    """A superhero with mystical or magical powers."""
    
    def __init__(self, name, secret_identity, powers, mana_level=100, energy_level=100):
        super().__init__(name, secret_identity, powers, energy_level)
        self.mana_level = mana_level
    
    def cast_spell(self, spell_power_index=0):
        """Cast a magical spell using mana."""
        if self.mana_level <= 0:
            return "Not enough mana to cast spells!"
        
        if spell_power_index < len(self.powers):
            spell = self.powers[spell_power_index]
            self.mana_level -= 20
            return f"{self.name} casts {spell}! Mana level: {self.mana_level}"
        return "Spell not available!"
    
    def meditate(self):
        """Restore mana through meditation."""
        self.mana_level = min(100, self.mana_level + 30)
        return f"Meditation complete! Mana restored to {self.mana_level}"
    
    def describe(self):  # Method overriding - polymorphism
        description = super().describe()
        return f"{description} | Mana: {self.mana_level}%"

# ==================== ASSIGNMENT 2: POLYMORPHISM CHALLENGE ====================

class Animal:
    """Base class for all animals."""
    
    def __init__(self, name, habitat):
        self.name = name
        self.habitat = habitat
    
    def move(self):
        """Base move method - to be overridden by subclasses."""
        return f"{self.name} moves in its habitat."
    
    def speak(self):
        """Base speak method - to be overridden by subclasses."""
        return f"{self.name} makes a sound."

class Bird(Animal):
    """Bird class that inherits from Animal."""
    
    def move(self):
        """Override move method for flying."""
        return f"{self.name} is flying high in the sky! 🕊️"
    
    def speak(self):
        """Override speak method for bird sounds."""
        return f"{self.name} says: Tweet tweet! 🎵"

class Fish(Animal):
    """Fish class that inherits from Animal."""
    
    def move(self):
        """Override move method for swimming."""
        return f"{self.name} is swimming gracefully in the water! 🐠"
    
    def speak(self):
        """Override speak method for fish sounds."""
        return f"{self.name} says: Blub blub! 💧"

class Mammal(Animal):
    """Mammal class that inherits from Animal."""
    
    def move(self):
        """Override move method for running/walking."""
        return f"{self.name} is running on the ground! 🐾"
    
    def speak(self):
        """Override speak method for mammal sounds."""
        return f"{self.name} says: Grrr! 🐯"

# ==================== DEMONSTRATION AND TESTING ====================

def demonstrate_superheroes():
    """Demonstrate the superhero classes and their functionality."""
    print("🦸 SUPERHERO DEMONSTRATION 🦸")
    print("=" * 50)
    
    # Create different types of superheroes
    iron_man = TechHero(
        "Iron Man", 
        "Tony Stark", 
        ["Repulsor Beams", "Flight", "AI Assistance"],
        ["Arc Reactor", "Jarvis AI", "Nanotech Suit"]
    )
    
    dr_strange = MysticHero(
        "Doctor Strange",
        "Stephen Strange",
        ["Time Manipulation", "Portal Creation", "Astral Projection"]
    )
    
    superman = Superhero(
        "Superman",
        "Clark Kent",
        ["Super Strength", "Flight", "Heat Vision", "X-Ray Vision"]
    )
    
    # Demonstrate functionality
    heroes = [iron_man, dr_strange, superman]
    
    for hero in heroes:
        print(f"\n{hero.describe()}")
        print(hero.use_power(0))
        print(hero.complete_mission("hard"))
        
        # Demonstrate specialized methods
        if isinstance(hero, TechHero):
            print(hero.use_gadget("Nanotech Suit"))
            print(hero.recharge())
        elif isinstance(hero, MysticHero):
            print(hero.cast_spell(1))
            print(hero.meditate())

def demonstrate_polymorphism():
    """Demonstrate polymorphism with animal classes."""
    print("\n\n🐾 POLYMORPHISM DEMONSTRATION 🐾")
    print("=" * 50)
    
    # Create different animals
    eagle = Bird("Eddie Eagle", "Mountains")
    goldfish = Fish("Goldie Goldfish", "Ocean")
    tiger = Mammal("Timmy Tiger", "Jungle")
    
    animals = [eagle, goldfish, tiger]
    
    for animal in animals:
        print(f"\n{animal.move()}")
        print(animal.speak())

def main():
    """Main function to run all demonstrations."""
    print("🚀 OBJECT-ORIENTED PROGRAMMING ASSIGNMENT 🚀")
    print("=" * 60)
    
    demonstrate_superheroes()
    demonstrate_polymorphism()
    
    print("\n" + "=" * 60)
    print("🎉 Assignment completed successfully! 🎉")

if __name__ == "__main__":
    main()