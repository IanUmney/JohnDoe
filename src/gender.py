import random
class Gender:
    """Assign random gender."""
    def __init__(self) -> str:
        self.gender = random.choice(['m', 'f'])