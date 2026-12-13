class Character:
    def __init__(self):
        self.name = ""
        self.weapon = ""
        self.armor = ""
        self.hp = 100

    def show(self):
        return (
            f"Имя: {self.name}, "
            f"Оружие: {self.weapon}, "
            f"Броня: {self.armor}, "
            f"Здоровье: {self.hp}"
        )


class CharacterBuilder:
    def __init__(self):
        self.character = Character()

    def set_name(self, name):
        self.character.name = name
        return self

    def set_weapon(self, weapon):
        self.character.weapon = weapon
        return self

    def set_armor(self, armor):
        self.character.armor = armor
        return self

    def set_hp(self, hp):
        self.character.hp = hp
        return self

    def build(self):
        result = self.character
        self.character = Character()
        return result