class Soldier:
    def __init__(self, name, rank, number):
        self.name = name
        self.__rank = rank
        self.__number = number

    def getting_rank(self):
        return self.__rank

    def confirm_number(self):
        return self.__number

    def promote(self):
        self.__rank += 1

    def demote(self):
        self.__rank -= 1

    @staticmethod
    def show_info(soldier):
        return f"Name: {soldier.name}, Rank: {soldier.__rank}, Number: {soldier.__number}"

soldier = Soldier("John Doe", 5, "12345")
print(soldier.getting_rank())  
print(soldier.confirm_number())  
soldier.promote()  
print(soldier.getting_rank())  
soldier.demote()  
print(soldier.getting_rank())  
print(Soldier.show_info(soldier))  