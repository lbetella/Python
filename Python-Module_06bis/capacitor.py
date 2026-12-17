from ex3 import TransformCreatureFactory


if __name__ == "__main__":
    factory = TransformCreatureFactory()
    animal_base = factory.create_base()
    animal_evolved = factory.create_evolved()
    print("Testing Creature with Transform capability\n base:")
    print(animal_base.describe())
    print(animal_base.attack())
    print(animal_base.transform())
    print(animal_base.attack())
    print(animal_base.revert())
    print(" evolved:")
    print(animal_evolved.describe())
    print(animal_evolved.attack())
    print(animal_evolved.transform())
    print(animal_evolved.attack())
    print(animal_evolved.revert())
