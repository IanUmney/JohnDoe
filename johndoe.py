from datetime import datetime
import argparse
import random
import string
import json
import re
from src import devices, government_id, banking
from src import car as vehicle
import sys
import csv



class JohnDoe:

    def __init__(self):
        """Initialize a JohnDoe object with optional parameters.

        Returns:
            None: User must either specify --print or call the JohnDoe.print() method to print information to CLI.

        Parameters:
        - gender (str): Gender of the individual ('m' or 'f'). If no gender given, random will be chosen.
        - name (str): Name of the individual. Can be first, first and last, or None.
        - dob (str): Date of birth in DD/MM/YYYY format.
        - docs (bool): Whether to generate identity documents.
         """

        self.gender = self.gender()  # Must be first as self.name relies on gender (m\f)
        self.name = self.name()
        self.dob = self.dob(self)
        self.phone = devices.Phone().generate()
        self.address = self.address()
        self.car = vehicle.Car(self.address['postcode']).generate()
        self.banking = banking.Banking().account_info
        self.gov_id = government_id.GOV_ID(
        name=self.name, birth=self.dob['dob'], gender=self.gender).generate()

    @staticmethod
    def gender():
        """
        Assign JD's gender by randomly generating one.
        """
        _rand_int = random.randint(1, 999)
        if _rand_int % 2 == 0:
            return "male"
        else:
            return "female"

    def name(self) -> str:
        """Generates Doe's name based on gender and random choice of first and last names."""
        def random_firstname():
            with open(f"./src/names/{self.gender}.txt") as forename_file:
                _line = forename_file.readlines()
                _random_firstname = random.choice(_line).strip()
                return _random_firstname

        def random_initial():
            i = random.choice(string.ascii_uppercase)
            return i

        def random_surname():
            with open(f"./src/names/surnames.txt") as surname_file:
                _line = surname_file.readlines()
                _random_surname = random.choice(_line).strip()
                return _random_surname
            
        generated_name = f"{random_firstname()} {random_initial()} {random_surname()}"
        return generated_name

    @staticmethod
    def dob(self) -> dict:
        """Assigns JD's date of birth by randomly generating a date based on UK age demographics as published
        by the Office for National Statistics (ONS).
            https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationestimates/datasets/populationestimatesforukenglandandwalesscotlandandnorthernireland

        Returns:
            String: Date of birth in the format of 'DD/MM/YYYY'.   
        """
        
        AGE_WEIGHTS = {
            "18-19": 0.059138, "20-24": 0.059925, "25-29": 0.065179, "30-34": 0.068439, "35-39": 0.069578, "40-44": 0.066015, "45-49": 0.060371,
            "50-54": 0.062528, "55-59": 0.066185, "60-64": 0.063488, "65-69": 0.053168, "70-74": 0.044677,
            "75-79": 0.042485, "80-84": 0.027620, "85-89": 0.016486, "90+": 0.009288
        }
        age_range = random.choices(list(AGE_WEIGHTS.keys()), weights=list(AGE_WEIGHTS.values()))[0]
        min = age_range.split("-")[0]
        max = age_range.split("-")[1] if "+" not in age_range else 126

        AGE = random.randint(int(min), int(max)) #Generated age

        curr_year = datetime.now().year
        curr_month = datetime.now().month

        birth_year = curr_year - AGE
        birth_month = random.randint(1, curr_month)
        birth_day = random.randint(1, 28)  # To avoid invalid dates

        r = {'age': AGE, "dob": f"{birth_day}/{birth_month}/{birth_year}"}
        
        return r

    @staticmethod
    def address() -> dict:
        """Assign JD's address by random choice and generation.

        House number:   Random integer 1 - 500.
        Street:         Random choice of popular UK street names.
        Area:           Random choice of any UK area.
        Postcode:       Based on area.

        Returns:
            Dictionary: Containing address information.
        """

        # Get random house number
        house_number = random.randint(1, 500)

        # Get random street name
        with open(f"./src/addresses/streets.txt", "r") as street_file:
            line = street_file.readlines()
            random_line = random.choice(line)
            street = random_line.strip()

        # Get random postcode and area
        with open(f"./src/addresses/postcodes.txt") as file:
            line = file.readlines()
            random_line = random.choice(line)

            postcode = random_line.strip().split(",")[0]
            area = random_line.strip().split(",")[1]

        return {"house_number": house_number,
                "street": street,
                "area": area,
                "postcode": postcode
                }

    def generate(self) -> dict:
        return self.__dict__
    
    def json(self) -> json:
        """Get the JohnDoe object information to CLI.

        Returns:
            Json: Takes JD's __dict__ and converts to Json with indent for readability.
        """
        return json.dumps(self.__dict__, indent=4)
    
    def csv(self):
        """Export the JohnDoe object information to a CSV format.

        Prints the CSV to the CLI and writes it to a file named 'johndoe.csv'.

        Returns:
            None
        """

        # Define CSV file name
        file_name = f"johndoe_{datetime.now().strftime('%d-%m-%y_%H:%M')} (x generations).csv" #UPDATE TO self.generations when implemented

        # Prepare data for CSV
        data = {
            "Name": self.name,
            "Gender": self.gender,
            "Age": self.dob['age'],
            "Date of Birth": self.dob['dob'],
            "Phone Number": self.phone['phone_number'],
            "Phone Provider": self.phone['provider'],
            "Address": f"{self.address['house_number']} {self.address['street']}, {self.address['area']}, {self.address['postcode']}",
            "Car": self.car['description'],
            "Bank Name": self.banking['bank'],
            "Sort Code": self.banking['sort_code'],
            "Account Number": self.banking['account_number'],
            "National Insurance Number": self.gov_id['nino'],
            "Passport Number": self.gov_id['passport']['passport_number'],
            "Passport Expiration Year": self.gov_id['passport']['expiration_year'],
            "NHS Number": self.gov_id['nhs_number'],
            "Driving License": self.gov_id['driving_license']
        }

        # Write to CSV file
        with open(file_name, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(data.keys())
            writer.writerow(data.values())

        # Print CSV to CLI
        print(f"CSV Output:\n{','.join(data.keys())}\n{','.join(map(str, data.values()))}")
        print(f"CSV file '{file_name}' has been created.")

def main():
    jd = JohnDoe()
    print(jd.csv())

    # print(f"{jd.name} is a {jd.gender} aged {jd.birth['age']} years old, born on {jd.birth['dob']} and she lives at {jd.address['house_number']} {jd.address['street']}, {jd.address['area']}, {jd.address['postcode']}.")
    # print(f"{jd.name} drives a {jd.car['description']}.")
    # print(f"{jd.name.split(" ")[0]}'s phone number is {jd.phone['phone_number']} ({jd.phone['provider']}) and her bank account is with {jd.banking['bank']} (Sort Code: {jd.banking['sort_code']}, Account Number: {jd.banking['account_number']}).")
    # print(f"{jd.name.split(" ")[0]}'s government-issued ID includes a National Insurance Number: {jd.gov_id['nino']}, Passport Number: {jd.gov_id['passport']['passport_number']} (expires in {jd.gov_id['passport']['expiration_year']}), NHS Number: {jd.gov_id['nhs_number']}, and Driving License: {jd.gov_id['driving_license']}.")
'''
John doe is a __ year old ___ living at ______. Her car is ___.
'''


if __name__ == "__main__":
    main()
