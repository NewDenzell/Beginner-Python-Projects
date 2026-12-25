import random
import json

class Hero:
    def __init__(self, name, level, xp, gold, inventory):
        self.name = name
        self.level = level
        self.xp = xp
        self.gold = gold
        self.inventory = inventory

    def get_stats(self):
        print(f"Level {self.level}, {self.xp} XP")
        print(f"{self.gold} Gold")
        print(f"Inventory Count: {len(self.inventory)}")
        print()

    def go_quest(self):
        gold_e = random.randrange(15,50)
        xp_e = random.randrange(20,60)
        self.gold = self.gold + gold_e
        self.xp = self.xp + xp_e
    
        print()
        input(f"You earned {gold_e} gold and {xp_e} XP from that quest! Well done!")

        if self.xp >= 100:
            self.xp = self.xp - 100
            self.level = self.level + 1
            input(f"{self.name} has leveled up to Level {self.level}!")

        input(f"You now have {self.gold} gold and while being at Level {self.level}, {self.xp} XP!")

        print()
        self.save()

        return self.gold, self.level, self.xp

    def buy_gear(self, item_name, cost):
        if self.gold >= cost:
            self.gold = self.gold - cost
            self.inventory.append(item_name)
            self.save()
            input(f"Purchased {item_name} for {cost} gold! You have {self.gold} gold left ")
        else:
            deficit = cost - self.gold
            input(f"Not enough gold for {item_name}! You need to earn {deficit} more gold to purchase this item!")
        print()

    def getInv(self):
        if len(self.inventory) == 0:
            print()
            input("Nothing to show here! Please purchase items on the shop!")
            print()
        else:
            print()
            print("Here are your items:")
            for item in self.inventory:
                print(item)
            input("Press ENTER to proceed!")
            print()
                
    def to_dict(self):
        return {"name": self.name, "level": self.level, "xp": self.xp, "gold": self.gold, "inventory": self.inventory}

    def save(self):
        self.to_dict()
        with open("save_file.json", "w") as file:
            json.dump(self.to_dict(), file)
        

try:
    with open("save_file.json", "r") as file:
        data = json.load(file)
        hero = Hero(
            data["name"],
            data["level"],
            data["xp"],
            data["gold"],
            data["inventory"],
        )
        
except (FileNotFoundError, json.JSONDecodeError):
    name = input("What is your name? ")
    level = 1
    xp = 0
    gold = 100
    inventory = []
    hero = Hero(name, level, xp, gold, inventory)

try:
    print(f"Welcome back, {hero.name}! Here are your stats:")
except NameError:
    hero.name = input(f"Welcome back, wait- what was your name again? ")
    hero.save()
    input(f"Ohh, I remember you now! Welcome back, {hero.name}! Here are your stats!")
    print()
    
while True:
    hero.get_stats()
    
    print("You can do the following today:")
    print("1.) Go on a Quest")
    print("2.) Visit the Shop")
    print("3.) View Inventory")
    print("4.) Save and Exit")
    choice = (input("What would you like to do today, traveller? "))
    choice = choice.strip().lower()

    if choice in ("go on a quest", "1"):
        hero.go_quest()
    elif choice in ("visit the shop", "2"):
        print()
        print("Welcome to the shop!")
        print("These three items are on stock today:")
        print("1.) Healing Potion - 20 Gold")
        print("2.) Medieval Sword - 30 Gold")
        print("3.) Spellbook - 50 Gold")
        buy = input("What would you like to purchase? If you don't want to purchase anything, please leave it blank! ")
        buy = buy.strip().lower()
        if buy in ("healing potion", "1"):
            hero.buy_gear("Healing Potion", 20)
        elif buy in ("medieval sword", "2"):
            hero.buy_gear("Medieval Sword", 30)
        elif buy in ("spellbook", "3"):
            hero.buy_gear("Spellbook", 50)
        elif buy == "":
            input("Thank you for coming to the shop!")
        else:
            print("Oops! Can you please fix your spelling? I'm not a good reader...")
    elif choice in ("view inventory", "3"):
        hero.getInv()
    elif choice in ("save and exit", "4"):
        print("Thank you for playing! Saving progress...")
        hero.save()
        break
    elif choice == "5":
        if hero.name != "bato dela rosa":
            print()
            hero.name = "bato dela rosa"
            hero.save()
            input("son do u think ur ahh is funny")
            input("u really thought there was some easter egg or sum shi")
            input("ur right tho, this is an easter egg")
            input("you wont like what happens after")
            input("i think you need to run")
            break
        else:
            print()
            input("???: woah")
            input("???: bato dela rosa what are u doing here")
            input("???: arent you supposed to be hiding or something bro")
            input("???: oh ur not dela rosa?")
            input("???: obviously dumahh i named u this bs")
            input("???: look buddy")
            input("???: ill fix yo name and reputation and save u from being in an egg hunt if you pay up")
            hero.name = input("???: ill give the details later, just gimme what u wanna be called again (TYPE HERE) ")
            input(f'???: "{hero.name}" huh,')
            input("???: what a bott THIS is what you wanna be called? holy")
            hero.save()
            input("???: fine fine, its final now")
            input("???: oh the cost? well..")
            input("???: ive always wanted to cra- PNP PO ITO OPEN UP")
            input("real bato dela rosa: UY I GOTTA DIP RQ TOL BRB")
            print("real bato dela rosa: CHILL LANG PNP IM JUST A CHILL G")
            break
                  
    else:
        print()
        print("Uh oh! Please check your spelling! I'm not that good at reading you know...")
    
    
                
