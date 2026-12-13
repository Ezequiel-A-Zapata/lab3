from abc import ABC, abstractmethod


class Archer(ABC):
    @abstractmethod
    def get_name(self):
        pass


class Warrior(ABC):
    @abstractmethod
    def get_name(self):
        pass


class HumanArcher(Archer):
    def get_name(self):
        return "Лучник людей"


class HumanWarrior(Warrior):
    def get_name(self):
        return "Воин людей"


class OrcArcher(Archer):
    def get_name(self):
        return "Лучник орков"


class OrcWarrior(Warrior):
    def get_name(self):
        return "Воин орков"


class ArmyFactory(ABC):
    @abstractmethod
    def create_archer(self):
        pass

    @abstractmethod
    def create_warrior(self):
        pass


class HumanFactory(ArmyFactory):
    def create_archer(self):
        return HumanArcher()

    def create_warrior(self):
        return HumanWarrior()


class OrcFactory(ArmyFactory):
    def create_archer(self):
        return OrcArcher()

    def create_warrior(self):
        return OrcWarrior()