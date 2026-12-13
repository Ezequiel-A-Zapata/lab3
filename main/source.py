from singleton import GameSettings
from factory_method import ArcherFactory, WarriorFactory
from abstract_factory import HumanFactory, OrcFactory
from builder import CharacterBuilder


print("Singleton")

settings1 = GameSettings()
settings2 = GameSettings()

settings1.volume = 70

print("Один и тот же объект:", settings1 is settings2)
print("Громкость первого объекта:", settings1.volume)
print("Громкость второго объекта:", settings2.volume)


print("\nFactory Method")

archer_factory = ArcherFactory()
warrior_factory = WarriorFactory()

archer = archer_factory.create_unit()
warrior = warrior_factory.create_unit()

print(archer.attack())
print(warrior.attack())


print("\n Abstract Factory")

human_factory = HumanFactory()
orc_factory = OrcFactory()

print("Армия людей:")
print(human_factory.create_archer().get_name())
print(human_factory.create_warrior().get_name())

print("Армия орков:")
print(orc_factory.create_archer().get_name())
print(orc_factory.create_warrior().get_name())


print("\nBuilder")

builder = CharacterBuilder()

character = (
    builder
    .set_name("Рыцарь")
    .set_weapon("Меч")
    .set_armor("Тяжёлая броня")
    .set_hp(150)
    .build()
)

print(character.show())