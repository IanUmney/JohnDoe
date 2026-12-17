import random, string, datetime

ALPHANUM = string.ascii_uppercase + string.digits

class GOV_ID:
    def __init__(self, name, birth, gender):
        self.name = name
        self.birth = birth
        self.gender = gender
        self.nino = self.generate_nino()
        self.passport = self.generate_passport()
        self.nhs_number = self.generate_nhs_number()
        self.driving_license = self.generate_driving_license()


    def generate_nino(self) -> str:
        prefix = "".join(random.choices(string.ascii_uppercase, k=2))
        number = f"{random.randint(0, 999999):06d}"
        suffix = random.choice(string.ascii_uppercase)
        return f"{prefix}{number}{suffix}"

    def generate_passport(self) -> str:
        _passport_number =  "".join(random.choices(string.digits, k=9))
        current_year = datetime.datetime.now().year
        expiration_year = current_year + 1 + random.randint(5, 10)
        return {"passport_number": _passport_number, "country_code": "GBR", "expiration_year": expiration_year}
    
    def generate_nhs_number(self) -> str:
        _prefix = 999
        return f"{_prefix}-{random.randint(0, 999)}-{random.randint(0, 9999)}"
    
    def generate_driving_license(self) -> str:
        dob = self.birth  # Get JD's date of birth

        # The first five characters of the surname
        # (padded with 9s if less than 5 characters)
        if len(self.name.split(" ")[-1].replace("'", "")) < 5:
            a = self.name.split(" ")[-1][:5].lower()
            while len(a) < 5:
                a += "9"
        else:
            a = self.name.split(" ")[-1][:5].lower()

        # The decade digit from the year of birth
        # (e.g. for 1987 it would be 8)
        b = str(dob).split("/")[2][2]

        # The month of birth (7th character incremented
        # by 5 if driver is female i.e. 51–62 instead of 01–12)
        if self.gender == "m":
            c = dob.split("/")[1]
        else:
            c = int(dob.split("/")[1]) + 5

        # The date within the month of birth
        d = dob.split("/")[0]

        # The year digit from the year of birth
        # (e.g. for 1987 it would be 7)
        e = dob.split("/")[2][3]

        # The first two initials of the first names
        # (padded with a 9 if no middle name)
        if len(self.name.split(" ")) >= 3:
            f_a = self.name.split(" ")[0][0]
            f_b = self.name.split(" ")[1][0]
            f = f_a + f_b
        else:
            f = "9"

        # Arbitrary digit – usually 9, but decremented to
        # differentiate drivers with the first 13 characters in common
        g = "9"  # todo make this dynamic (as above with db)

        # Two computer check digits
        h = f"{random.choice(string.ascii_uppercase)}" \
            f"{random.choice(string.ascii_uppercase)}"

        # Appended, two digits representing the licence issue, which increases
        # by 1 for each licence issued
        i = f"{random.randint(1, 9)}"

        return "{}{}{}{}{}{}{}{} {}".format(a.upper(), b, c, d, e, f, g, h, i)

    def generate(self) -> dict:
        return {
            "nino": self.nino,
            "passport": self.passport,
            "nhs_number": self.nhs_number,
            "driving_license": self.driving_license
        }