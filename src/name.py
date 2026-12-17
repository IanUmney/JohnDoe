import random
import string



class Name:
    """
    Generate a random male.femal name, middle initial, and surname based on the specified gender.
    """

    def __init__(self, gender: str="m"):
        self.gender = gender
        self.name = self.name()


    def name(self) -> str:
        def random_firstname():
            with open(f"src/personal/names/{self.gender}.txt") as forename_file:
                _line = forename_file.readlines()
                _random_firstname = random.choice(_line).strip()
                return _random_firstname

        def random_initial():
            i = random.choice(string.ascii_uppercase)
            return i

        def random_surname():
            with open(f"src/personal/names/surnames.txt") as surname_file:
                _line = surname_file.readlines()
                _random_surname = random.choice(_line).strip()
                return _random_surname
            
        generated_name = f"{random_firstname()} {random_initial()} {random_surname()}"
        return generated_name