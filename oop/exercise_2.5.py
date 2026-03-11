from abc import abstractmethod

ZOO_NAME = "Hayaton"

class Animal:
    zoo_name = ZOO_NAME
    def __init__(self , name, hunger = 0):
        self._name = name
        self._hunger = hunger

    def get_name(self):
        return self._name
    
    def is_hungry(self):
        return self._hunger > 0
    
    def feed(self):
        self._hunger = max(0, self._hunger - 1)

    @abstractmethod
    def talk(self):
        pass

class Dog(Animal):
    def talk(self):
        print("woof woof")

    def fetch_stick(self):
        print("There you go, sir!")

class Cat(Animal):
    def talk(self):
        print("meow")

    def chase_laser(self):
        print("Meeeeow")

class Skunk(Animal):
    def __init__(self, name, hunger=0, stink_count=6):
        super().__init__(name, hunger)
        self._stink_count = stink_count
    
    def talk(self):
        print("tsssss")
        
    def stink(self):
        print("Dear lord!")

class Unicorn(Animal):
    def talk(self):
        print("Good day, darling")
        
    def sing(self):
        print("I’m not your toy...")

class Dragon(Animal):
    def __init__(self, name, hunger=0, color="Green"):
        super().__init__(name, hunger)
        self._color = color
    
    def talk(self):
        print("Raaaawr")
        
    def breath_fire(self):
        print("$@#$#@$")

def main():
    zoo_lst = [
               Dog("Doggo", 80),
               Cat("Kitty", 80),
               Skunk("Stinky Jr.", 80),
               Unicorn("Clair", 80),
               Dragon("McFly", 80)
              ]
    zoo_lst.append(Dog("Brownie", 10))
    zoo_lst.append(Cat("Zelda", 3))
    zoo_lst.append(Skunk("Stinky"))
    zoo_lst.append(Unicorn("Keith", 7))
    zoo_lst.append(Dragon("Lizzy", 1450))
    
    for animal in zoo_lst:
        if animal.is_hungry():
            print(str(type(animal)) + " ", end="")
            print(animal.get_name())
            while(animal.is_hungry()):
                animal.feed()
        animal.talk()
        
        animal_type = type(animal)
        if animal_type is Dog:
            animal.fetch_stick()
        elif animal_type is Cat:
            animal.chase_laser()
        elif animal_type is Skunk:
            animal.stink()
        elif animal_type is Unicorn:
            animal.sing()
        elif animal_type is Dragon:
            animal.breath_fire()
    
    print(Animal.zoo_name)
    

if __name__ == "__main__":
    main()