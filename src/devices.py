import random
import string
from pathlib import Path


class Phone:
    """
    Generates phone data including phone number, provider, brand, model, IMEI, MAC address, and serial number.
    The phone number is generated based on a list of UK mobile prefixes and providers read from a text file. 
    The IMEI is generated using the TAC (Type Allocation Code) for the chosen brand and model. 
    The MAC address is generated randomly
    The serial number is generated based on the brand    
    """

    ALPHANUM = string.ascii_uppercase + string.digits

    TAC_REGISTRY = {
        "Apple": {
            "iPhone 16 Pro": "35326839",
            "iPhone 16": "35999964",
            "iPhone 15 Pro Max": "35135967",
            "iPhone 15": "35168257",
            "iPhone 14": "35723225",
        },
        "Google": {
            "Pixel 9 (GUR25)": "35026680",
            "Pixel 9 (Alt)": "35562419",
            "Pixel 8 Pro": "35163643",
            "Pixel 8": "35748189",
            "Pixel 7": "35214374",
        },
        "Samsung": {
            "Galaxy S24 Ultra": "35048562",
            "Galaxy S24": "35293567",
            "Galaxy S23 Ultra": "35894123",
            "Galaxy S23": "35027939",
            "Galaxy A54 5G": "35319621",
        },
    }

    def __init__(self, numbers_file: str = "./src/mobile_numbers.txt"):
        self.numbers_path = Path(numbers_file)
        self._prefixes = self._load_prefixes()

    def _load_prefixes(self) -> list[tuple[str, str]]:
        """Reads and caches (prefix, provider) pairs once at startup."""
        entries = []
        with self.numbers_path.open("r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split(" ")
                if parts and parts[0]:
                    """
                    The prefix is overridden to 077009 to iliminate the potential for generating a real phone number. 
                    There are no providers which use this prefix, so it is safe to use for testing purposes.
                    The overridden value comes from a list of real UK mobile prefixes and providers. 
                    Prefixes are typically 5-6 digits long and are used to identify the mobile network operator.
                    The rest of number is randomly generated. 
                    """
                    # prefix = parts[0]
                    prefix = "077009"
                    provider = " ".join(parts[1:])
                    entries.append((prefix, provider))
        return entries

    def _generate_phone_number(self) -> tuple[str, str]:
            prefix, provider = random.choice(self._prefixes)
            remaining = max(0, 11 - len(prefix))
            suffix = "".join(str(random.randint(0, 9)) for _ in range(remaining))
            return f"{prefix}{suffix}", provider

    def _generate_serial(self, brand: str) -> str | None:
        if brand == "Apple":
            return "".join(random.choices(self.ALPHANUM, k=10))
        if brand == "Samsung":
            factory = random.choice(["58", "5C", "37", "Z8"])
            date_code = random.choice(["W1", "W6", "X3", "Y2"])
            unit_id = "".join(random.choices(self.ALPHANUM, k=6))
            return f"R{factory}{date_code}{unit_id}"
        if brand == "Google":
            y_code = str(random.randint(2022, 2026))[-1]
            m_code = f"{random.randint(1, 12):X}"
            d_code = f"{random.randint(1, 28):02d}"
            factory_code = f"{random.randint(0, 9)}" + "".join(
                random.choices(string.ascii_uppercase, k=4)
            )
            unit_seq = "".join(random.choices(self.ALPHANUM, k=5))
            return f"{y_code}{m_code}{d_code}{factory_code}{unit_seq}"
        return None

    @staticmethod
    def _generate_imei(tac: str) -> str:
        serial = f"{random.randint(0, 999999):06d}"
        base = f"{tac}{serial}"

        total = 0
        for i, digit in enumerate(reversed(base)):
            n = int(digit)
            if i % 2 == 0:
                n *= 2
                if n > 9:
                    n -= 9
            total += n

        check_digit = (10 - (total % 10)) % 10
        return f"{base}{check_digit}"

    @staticmethod
    def _generate_mac(separator: str = ":") -> str:
        mac_bytes = [random.randint(0x00, 0xFF) for _ in range(6)]
        # Set bit 1 (locally administered) to 1, and bit 0 (multicast) to 0
        mac_bytes[0] = (mac_bytes[0] & 0xFE) | 0x02
        return separator.join(f"{b:02X}" for b in mac_bytes)

    def generate(self) -> dict:
        chosen_brand = random.choice(list(self.TAC_REGISTRY.keys()))
        chosen_model = random.choice(list(self.TAC_REGISTRY[chosen_brand].keys()))
        tac = self.TAC_REGISTRY[chosen_brand][chosen_model]
        phone_number, provider = self._generate_phone_number()

        return {
            "phone_number": phone_number,
            "provider": provider,
            "brand": chosen_brand,
            "model": chosen_model,
            "imei": self._generate_imei(tac),
            "mac_address": self._generate_mac(),
            "serial_number": self._generate_serial(chosen_brand)
        }

    def generate_batch(self, count: int, brand: str | None = None) -> list[dict]:
        return [self.generate(brand=brand) for _ in range(count)]


class IP_ADDRESS:
    """
    Generates random IPv4 addresses based on UK IP blocks.
    The genuine UK IP blocks are stored in CSV format with each line containing a start and end IP of genuine UK IP blocks. 
    The class reads the CSV file, converts the IPs to integers, and generates random IPs within those ranges.
    """

    def __init__(self):
        self.ip_address = self.generate_random_ip()

    def generate_random_ip(self) -> str:
        # Get random line from IP csv file
        with open(f"src/addresses/ip_address.csv") as f:
            ip_range = next(f)
            for num, aline in enumerate(f, 2):
                if random.randrange(num):
                    continue
                ip_range = aline.strip("\n")

        # Get start of IP block
        ip_start = ip_range.split(",")[0]
        so1 = int(ip_start.split(".")[0])
        so2 = int(ip_start.split(".")[1])
        so3 = int(ip_start.split(".")[2])
        so4 = int(ip_start.split(".")[3])

        # Get end of IP block
        ip_end = ip_range.split(",")[1]
        eo1 = int(ip_end.split(".")[0])
        eo2 = int(ip_end.split(".")[1])
        eo3 = int(ip_end.split(".")[2])
        eo4 = int(ip_end.split(".")[3])

        # Generate random IP in block
        ip1 = random.randint(so1, eo1)
        ip2 = random.randint(so2, eo2)
        ip3 = random.randint(so3, eo3)
        ip4 = random.randint(so4, eo4)

        return "{}.{}.{}.{}".format(ip1, ip2, ip3, ip4)

if __name__ == "__main__":
    print(Phone().generate())