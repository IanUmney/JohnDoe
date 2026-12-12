import random
import string
from pathlib import Path
from pprint import pprint


class Phone:
    """
    Generates realistic mock phone data, including brand, model, Luhn-valid IMEI,
    locally administered MAC address, manufacturer-specific serial number,
    and phone number with an associated provider.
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
                    prefix = parts[0]
                    provider = " ".join(parts[1:])
                    entries.append((prefix, provider))
        return entries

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

    def _generate_phone_number(self) -> tuple[str, str]:
        prefix, provider = random.choice(self._prefixes)
        remaining = max(0, 11 - len(prefix))
        suffix = "".join(str(random.randint(0, 9)) for _ in range(remaining))
        return f"{prefix}{suffix}", provider

    def generate(self, brand: str | None = None, model: str | None = None) -> dict:
        chosen_brand = brand or random.choice(list(self.TAC_REGISTRY.keys()))
        chosen_model = model or random.choice(list(self.TAC_REGISTRY[chosen_brand].keys()))
        tac = self.TAC_REGISTRY[chosen_brand][chosen_model]
        phone_number, provider = self._generate_phone_number()

        return {
            "brand": chosen_brand,
            "model": chosen_model,
            "imei": self._generate_imei(tac),
            "mac_address": self._generate_mac(),
            "serial_number": self._generate_serial(chosen_brand),
            "phone_number": phone_number,
            "provider": provider,
        }

    def generate_batch(self, count: int, brand: str | None = None) -> list[dict]:
        return [self.generate(brand=brand) for _ in range(count)]


if __name__ == "__main__":
    generator = PhoneGenerator("./src/mobile_numbers.txt")
    pprint(generator.generate())
