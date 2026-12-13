from abc import ABC, abstractmethod


class Unit(ABC):
    @abstractmethod
    def attack(self):
        pass


class Archer(Unit):
    def attack(self):
        return "Лучник стреляет из лука"


class Warrior(Unit):
    def attack(self):
        return "Воин атакует мечом"


class UnitFactory(ABC):
    @abstractmethod
    def create_unit(self):
        pass


class ArcherFactory(UnitFactory):
    def create_unit(self):
        return Archer()


class WarriorFactory(UnitFactory):
    def create_unit(self):
        return Warrior()