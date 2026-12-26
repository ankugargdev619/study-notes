# Positional arguments
def describe_pet(animal_type, pet_name):
    """Display the information about the pet."""
    print(f"\nI have a {animal_type}")
    print(f"My {animal_type}'s name is {pet_name.title()}.")


describe_pet("cat", "jennifer")

# Keyword arguments
describe_pet(pet_name="rita", animal_type="lizard")


# Default values
def default_pet(pet_name, animal_type="dog"):
    """Display the information about the pet."""
    print(f"\nI have a {animal_type}")
    print(f"My {animal_type}'s name is {pet_name.title()}.")


default_pet(pet_name="Rocky")
default_pet("Jackie")
