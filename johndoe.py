from datetime import datetime
import argparse
import random
import string
import json
import csv
import os
import subprocess
from pathlib import Path
import sys


from src import *

BASE_DIR = Path(__file__).resolve().parent
EXPORT_DIR = BASE_DIR / "exports"

profiles = []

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

        self.gender = Gender().gender
        # self.gender = Gender # Must be first as self.name relies on gender (m\f)
        self.name = Name(self.gender).name
        self.dob = self.dob(self)
        self.phone = Phone().generate()
        self.address = self.address()
        self.car = Car(self.address['postcode']).generate()
        self.banking = Banking().account_info
        self.gov_id = GOV_ID(name=self.name, birth=self.dob['dob'], gender=self.gender).generate()    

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
        max = age_range.split("-")[1] if "-" in age_range else 126

        AGE = random.randint(int(min.strip("+")), int(max)) 

        curr_year = datetime.now().year
        curr_month = datetime.now().month

        birth_year = curr_year - AGE
        birth_month = random.randint(1, curr_month)
        birth_day = random.randint(1, 28)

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
        with open(f"./src/address/streets.txt", "r") as street_file:
            line = street_file.readlines()
            random_line = random.choice(line)
            street = random_line.strip()

        # Get random postcode and area
        with open(f"./src/address/postcodes.txt") as file:
            line = file.readlines()
            random_line = random.choice(line)

            postcode = random_line.strip().split(",")[0]
            area = random_line.strip().split(",")[1]

        return {"house_number": house_number,
                "street": street,
                "area": area,
                "postcode": postcode
                }

    def generate(self, count: int = 1) -> list:
        global profiles
        profiles = []
        for _ in range(count):
            jd = {
                "gender": self.gender,
                "name": self.name,
                "dob": self.dob,
                "phone": self.phone,
                "address": self.address,
                "car": self.car,
                "banking": self.banking,
                "gov_id": self.gov_id
            }
            profiles.append(jd)
        return profiles
    
    def json(self) -> json:
        """Output the JohnDoe object information to a JSON file.

        Writes the JSON data to a file named 'johndoe.json'.

        Returns:
            None
        """
        if not profiles:
            print("No data to write to JSON.")
            return

        try:
            directory = EXPORT_DIR / "json"
            directory.mkdir(parents=True, exist_ok=True)
            file_name = directory / (f"johndoe_{datetime.now().strftime('%d-%m-%y_%H-%M')} ({len(profiles)} generations).json")
            json.dumps(profiles, indent=4)  # Pretty-print JSON to CLI

            with file_name.open("w", encoding="utf-8") as file:
                json.dump(profiles, file, indent=4)

            print(f"JSON file '{file_name}' has been created.")

        except OSError as e:
            print(f"Export failed: {e}")
    
    def csv(self):
        """Export the JohnDoe object information to a CSV format.

        Prints the CSV to the CLI and writes it to a file named 'johndoe.csv'.

        Returns:
            None
        """

        if not profiles:
            print("No data to write to CSV.")
            return

        directory = EXPORT_DIR / "csv"
        directory.mkdir(parents=True, exist_ok=True)
        file_name = directory / (f"johndoe_{datetime.now().strftime('%d-%m-%y_%H-%M')}({len(profiles)} generations).csv")

        with open(file_name, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=profiles[0].keys())
            writer.writeheader() 
            writer.writerows(profiles) 

        
        print(f"CSV file '{file_name}' has been created.")

def main():
    jd = JohnDoe().generate()
    # profiles = jd.generate(count=1)
    # json.dumps(jd, indent=4)  # Pretty-print JSON to CLI)
    import pprint
    # pprint.pprint(jd)
    print(jd)

    # jd.json()
    # jd.csv()

if __name__ == "__main__":
    main()
