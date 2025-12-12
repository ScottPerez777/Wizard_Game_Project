import random

# Base Character class
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health

    def attack(self, opponent):
        damage = random.randint(self.attack_power - 5, self.attack_power + 5)
        opponent.health -= damage
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")

    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")

    def heal(self):
        heal_amount = random.randint(10, 20)
        self.health = min(self.max_health, self.health + heal_amount)
        print(f"{self.name} heals for {heal_amount} health! Current health: {self.health}")

# Warrior class (inherits from Character)
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)

    def throw_ax(self, opponent):
        damage = 25
        opponent.health -= damage
        print(f"{self.name} throws an ax at {opponent.name} for {damage} damage!")

    def defensive_stance(self):
        heal_amount = random.randint(5, 10)
        self.health = min(self.max_health, self.health + heal_amount)
        print(f"{self.name} takes a Defensive Stance and regains {heal_amount} health! Current health: {self.health}")

# Mage class (inherits from Character)
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)

    def throw_lightning(self, opponent):
        damage = 45
        opponent.health -= damage
        print(f"{self.name} throws lightning at {opponent.name} for {damage} damage!")

    def magic_barrier(self):
        heal_amount = random.randint(5, 10)
        self.health = min(self.max_health, self.health + heal_amount)
        print(f"{self.name} creates a Magic Barrier and regains {heal_amount} health! Current health: {self.health}")

# EvilWizard class (inherits from Character)
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    def regenerate(self):
        self.health += 5
        print(f"{self.name} regenerates 5 health! Current health: {self.health}")

# Archer class (inherits from Character)
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=110, attack_power=20)

    def quick_shot(self, opponent):
        damage = 40
        opponent.health -= damage
        print(f"{self.name} uses Quick Shot on {opponent.name} for {damage} damage!")

    def evade(self):
        print(f"{self.name} evades the next attack!")

    def swift_evade(self):
        heal_amount = random.randint(5, 10)
        self.health = min(self.max_health, self.health + heal_amount)
        print(f"{self.name} uses Swift Evade and regains {heal_amount} health! Current health: {self.health}")

# Paladin class (inherits from Character)
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=18)

    def holy_strike(self, opponent):
        damage = 50
        opponent.health -= damage
        print(f"{self.name} uses Holy Strike on {opponent.name} for {damage} damage!")

    def divine_shield(self):
        print(f"{self.name} uses Divine Shield and blocks the next attack!")

    def shield_block(self):
        heal_amount = random.randint(5, 10)
        self.health = min(self.max_health, self.health + heal_amount)
        print(f"{self.name} uses Shield Block and regains {heal_amount} health! Current health: {self.health}")

def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer")
    print("4. Paladin")

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return Archer(name)
    elif class_choice == '4':
        return Paladin(name)
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)

def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. Block")
        print("5. View Stats")

        choice = input("Choose an action: ")

        if choice == '1':
            player.attack(wizard)
        elif choice == '2':
            # Use special ability based on character class
            if isinstance(player, Warrior):
                player.throw_ax(wizard)
            elif isinstance(player, Mage):
                player.throw_lightning(wizard)
            elif isinstance(player, Archer):
                player.quick_shot(wizard)
            elif isinstance(player, Paladin):
                player.holy_strike(wizard)
            else:
                # Fallback for any other classes
                print(f"{player.name} uses a special attack!")
                damage = player.attack_power + 5
                wizard.health -= damage
                print(f"{player.name} deals {damage} damage to {wizard.name}!")
        elif choice == '3':
            player.heal()
        elif choice == '4':
            # Use block ability based on character class
            if isinstance(player, Warrior):
                player.defensive_stance()
            elif isinstance(player, Mage):
                player.magic_barrier()
            elif isinstance(player, Archer):
                player.swift_evade()
            elif isinstance(player, Paladin):
                player.shield_block()
            else:
                # Fallback block
                heal_amount = random.randint(5, 10)
                player.health = min(player.max_health, player.health + heal_amount)
                print(f"{player.name} blocks and regains {heal_amount} health! Current health: {player.health}")
        elif choice == '5':
            player.display_stats()
            wizard.display_stats()
        else:
            print("Invalid choice! Please choose 1, 2, 3, 4, or 5.")
            continue

        # Check if wizard is defeated
        if wizard.health <= 0:
            print(f"\n🎉 Congratulations! You have defeated {wizard.name}!")
            break

        # Wizard's turn
        print(f"\n--- {wizard.name}'s Turn ---")
        if wizard.health > 0:
            # Wizard regenerates first
            wizard.regenerate()
            # Then attacks
            wizard.attack(player)
            
            # Check if player is defeated
            if player.health <= 0:
                print(f"\n💀 Game Over! {player.name} has been defeated!")
                break

# Main game function
def main():
    print("🧙‍♂️ Welcome to the Wizard Battle Game! 🧙‍♂️")
    print("=" * 50)
    
    # Create player character
    player = create_character()
    print(f"\n✨ Welcome, {player.name} the {player.__class__.__name__}!")
    
    # Create evil wizard
    wizard = EvilWizard("Dark Sorcerer")
    print(f"💀 A wild {wizard.name} appears!")
    
    # Display initial stats
    print("\n--- Battle Begins! ---")
    player.display_stats()
    wizard.display_stats()
    
    # Start battle
    battle(player, wizard)
    
    print("\nThanks for playing!")

# Run the game
if __name__ == "__main__":
    main()
