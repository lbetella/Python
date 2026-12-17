from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory


def battle(factory1: CreatureFactory, factory2: CreatureFactory) -> None:
    print("Testing battle")
    animal_base1 = factory1.create_base()
    animal_base2 = factory2.create_base()
    print(animal_base1.describe())
    print(" vs.")
    print(animal_base2.describe())
    print(" fight!")
    print(animal_base1.attack())
    print(animal_base2.attack())


def creator(factory: CreatureFactory) -> None:
    print("Testing factory")
    animal_base = factory.create_base()
    animal_evolved = factory.create_evolved()
    print(animal_base.describe())
    print(animal_base.attack())
    print(animal_evolved.describe())
    print(animal_evolved.attack())


if __name__ == "__main__":
    first_factory = FlameFactory()
    second_factory = TransformCreatureFactory()
    creator(first_factory)
    print()
    creator(second_factory)
    print()
    battle(first_factory, second_factory)
