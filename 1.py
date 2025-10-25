class Parrot:


    
    species = "bird"



    def __init__(self,age,name):
        self.name = name
        self.age = age


Blu = Parrot(15,"Blu")
Woo = Parrot(10,"Woo")



print("Blu is a {}".format(Blu.species))
print("Woo is a {}".format(Woo.species))



print("{} is {} years old".format(Blu.name,Blu.age))
print("{} is {} years old".format(Woo.name,Woo.age))