class Character:
    
    def character_info(self):
        print("Game Character Created")


class Warrior(Character):
    
    def weapon(self):
        print("Warrior uses Sword")


class SuperWarrior(Warrior):
    
    def special_power(self):
        print("Super Power Activated")


s = SuperWarrior()

s.character_info()
s.weapon()
s.special_power()