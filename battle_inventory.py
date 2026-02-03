class Character:
    def __init__(self, name):
        self.name = name
        self.health = 100#default
        self.gold = 50#default
        self.max_health=100#default
        
    def display_status(self):
        print("===Karakter Durumu===")
        print("İsim: ", self.name)
        print("Sağlık: ", self.health)
        print("Altın: ", self.gold)
        print(f"Sağlık durumu: {self.health} / {self.max_health}")
        print()

    
    def take_damage(self, amount):
        self.health= max(0, self.health - amount) 

    def is_alive(self):
        return self.health > 0
    
    def heal(self, amount):
        self.health = self.health + amount
        if self.health > self.max_health:
            self.health = self.max_health


player = Character("Test")
player.display_status()
player.take_damage(1)
player.display_status()
print(f"Karakter hayatta mı? {player.is_alive()}")



        

