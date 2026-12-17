"""Generate JD's banking information.

    Sortcode:       Random from list of UK banks
    Bank:           Based on sortcode
    Account Number: Randomly generated
    Card number:    Accurate initial Randomly generated
    Provider:       Based on card number's first 6 digits
    Expiry date:    Randomly generated
    CVV:            Randomly Generated

    Returns:
        Dictionary: Containing banking information.
    """

import random
from datetime import datetime

class Banking:
    def __init__(self):
        self.account_info = self.account_details()
  
    def account_details(self) -> dict:
        """Gets a random line from file to use for generation."""

        with open("src/bank/sortcodes.txt", "r") as f:
            lines = f.readlines()
            l = random.choice(lines)

            sort = l.split("\t")[0]
            _sort_code = f"{sort[0:2]}-{sort[2:4]}-{sort[4:6]}"

            _bank = l.split("\t")[1].strip("\n")

            _account_number = random.randint(12345678, 87654321)

            return {"sort_code": _sort_code,
                    "account_number": _account_number,
                    "bank": _bank}

        # Get genuine card number and provider
        with open(f"./src/bank/cards.txt", "r") as file:
            rl = file.readlines()
            for x in rl:
                number = x.split(" ")[0].strip()
                provider = x.split(" ")[1].strip()

        # Concatenate random 10-digit number to complete card
        number = number + str(random.randint(0o000_0000_00, 9999_9999_99))

        # Random expiry date 1-5 years in the future
        current_year = datetime.now().year
        expiry_date = str(random.randint(1, 12)) + "/" + str(random.randint(current_year + 1, current_year + 5))

        # Random CVV
        cvv = str(random.randint(123, 987))

        account_number = account_details()["account_number"]
        sort_code = account_details()["sort_code"]
        bank = account_details()["bank"]

        return {"bank": bank,
                "sort_code": sort_code,
                "account_number": account_number,
                "card_number": f"{number[:4]} {number[4:8]} {number[8:12]} {number[12:16]}",
                "provider": provider,
                "expiry_date": expiry_date,
                "cvv": cvv
                }
