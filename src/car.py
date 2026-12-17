CARS = [
  { "make": "Ford", "model": "Fiesta", "category": "Car", "wmi": "WF0", "vds": "JXXGAJ", "plant": "A", "min_year": 2008, "max_year": 2023 },
  { "make": "Ford", "model": "Focus", "category": "Car", "wmi": "WF0", "vds": "NXXGCH", "plant": "L", "min_year": 2011, "max_year": 2025 },
  { "make": "Ford", "model": "Puma", "category": "Car", "wmi": "WF0", "vds": "2XXERK", "plant": "C", "min_year": 2019, "max_year": 2026 },
  { "make": "Ford", "model": "Kuga", "category": "Car", "wmi": "WF0", "vds": "FXXWPM", "plant": "V", "min_year": 2013, "max_year": 2026 },
  { "make": "Ford", "model": "Transit Custom", "category": "Van", "wmi": "WF0", "vds": "YXXTTG", "plant": "K", "min_year": 2012, "max_year": 2026 },
  { "make": "Ford", "model": "Ranger", "category": "Pickup", "wmi": "6FP", "vds": "XXMJ2P", "plant": "R", "min_year": 2012, "max_year": 2026 },

  { "make": "Vauxhall", "model": "Corsa", "category": "Car", "wmi": "W0L", "vds": "0XEP68", "plant": "4", "min_year": 2014, "max_year": 2019 },
  { "make": "Vauxhall", "model": "Corsa", "category": "Car", "wmi": "VXK", "vds": "UPHMH0", "plant": "4", "min_year": 2019, "max_year": 2026 },
  { "make": "Vauxhall", "model": "Astra", "category": "Car", "wmi": "W0V", "vds": "BD6E80", "plant": "G", "min_year": 2015, "max_year": 2021 },
  { "make": "Vauxhall", "model": "Astra", "category": "Car", "wmi": "VR3", "vds": "FPHNS0", "plant": "Y", "min_year": 2021, "max_year": 2026 },
  { "make": "Vauxhall", "model": "Mokka", "category": "Car", "wmi": "VXK", "vds": "USHNS0", "plant": "P", "min_year": 2020, "max_year": 2026 },
  { "make": "Vauxhall", "model": "Vivaro", "category": "Van", "wmi": "VXE", "vds": "V1ZKP0", "plant": "Z", "min_year": 2019, "max_year": 2026 },

  { "make": "Volkswagen", "model": "Golf", "category": "Car", "wmi": "WVW", "vds": "ZZZ1KZ", "plant": "W", "min_year": 2009, "max_year": 2019 },
  { "make": "Volkswagen", "model": "Golf", "category": "Car", "wmi": "WVW", "vds": "ZZZCDZ", "plant": "W", "min_year": 2020, "max_year": 2026 },
  { "make": "Volkswagen", "model": "Polo", "category": "Car", "wmi": "WVW", "vds": "ZZZAWZ", "plant": "Y", "min_year": 2017, "max_year": 2026 },
  { "make": "Volkswagen", "model": "Tiguan", "category": "Car", "wmi": "WVG", "vds": "ZZZ5NZ", "plant": "W", "min_year": 2016, "max_year": 2026 },
  { "make": "Volkswagen", "model": "ID.3", "category": "EV", "wmi": "WVW", "vds": "ZZZE1Z", "plant": "Z", "min_year": 2020, "max_year": 2026 },
  { "make": "Volkswagen", "model": "Transporter", "category": "Van", "wmi": "WV1", "vds": "ZZZ7HZ", "plant": "H", "min_year": 2010, "max_year": 2025 },

  { "make": "Nissan", "model": "Qashqai", "category": "Car", "wmi": "SJN", "vds": "FAAJ11", "plant": "U", "min_year": 2014, "max_year": 2021 },
  { "make": "Nissan", "model": "Qashqai", "category": "Car", "wmi": "SJN", "vds": "FAAJ12", "plant": "U", "min_year": 2021, "max_year": 2026 },
  { "make": "Nissan", "model": "Juke", "category": "Car", "wmi": "SJN", "vds": "FAAF16", "plant": "U", "min_year": 2019, "max_year": 2026 },
  { "make": "Nissan", "model": "Leaf", "category": "EV", "wmi": "SJN", "vds": "FAAZE1", "plant": "U", "min_year": 2018, "max_year": 2025 },

  { "make": "Toyota", "model": "Yaris", "category": "Car", "wmi": "VNK", "vds": "KAC3D3", "plant": "A", "min_year": 2012, "max_year": 2026 },
  { "make": "Toyota", "model": "Corolla", "category": "Car", "wmi": "SB1", "vds": "K93BE0", "plant": "E", "min_year": 2019, "max_year": 2026 },
  { "make": "Toyota", "model": "C-HR", "category": "Car", "wmi": "NMT", "vds": "K3BX00", "plant": "R", "min_year": 2016, "max_year": 2026 },
  { "make": "Toyota", "model": "RAV4", "category": "Car", "wmi": "JTM", "vds": "W3FV00", "plant": "D", "min_year": 2019, "max_year": 2026 },

  { "make": "BMW", "model": "1 Series", "category": "Car", "wmi": "WBA", "vds": "7K3200", "plant": "7", "min_year": 2019, "max_year": 2026 },
  { "make": "BMW", "model": "3 Series", "category": "Car", "wmi": "WBA", "vds": "5F3200", "plant": "F", "min_year": 2019, "max_year": 2026 },
  { "make": "BMW", "model": "X3", "category": "Car", "wmi": "WBA", "vds": "UZ3600", "plant": "L", "min_year": 2017, "max_year": 2024 },
  { "make": "MINI", "model": "Hatch", "category": "Car", "wmi": "WMW", "vds": "XU1200", "plant": "2", "min_year": 2014, "max_year": 2024 },

  { "make": "Audi", "model": "A1", "category": "Car", "wmi": "WAU", "vds": "ZZZGB0", "plant": "R", "min_year": 2018, "max_year": 2026 },
  { "make": "Audi", "model": "A3", "category": "Car", "wmi": "WAU", "vds": "ZZZ8V0", "plant": "A", "min_year": 2012, "max_year": 2020 },
  { "make": "Audi", "model": "A3", "category": "Car", "wmi": "WAU", "vds": "ZZZGY0", "plant": "A", "min_year": 2020, "max_year": 2026 },
  { "make": "Audi", "model": "Q3", "category": "Car", "wmi": "WAU", "vds": "ZZZF30", "plant": "1", "min_year": 2018, "max_year": 2026 },

  { "make": "Mercedes-Benz", "model": "A-Class", "category": "Car", "wmi": "W1K", "vds": "177084", "plant": "J", "min_year": 2019, "max_year": 2026 },
  { "make": "Mercedes-Benz", "model": "C-Class", "category": "Car", "wmi": "WDD", "vds": "205004", "plant": "R", "min_year": 2014, "max_year": 2021 },
  { "make": "Mercedes-Benz", "model": "C-Class", "category": "Car", "wmi": "W1K", "vds": "206041", "plant": "R", "min_year": 2021, "max_year": 2026 },
  { "make": "Mercedes-Benz", "model": "Sprinter", "category": "Van", "wmi": "W1V", "vds": "907633", "plant": "P", "min_year": 2019, "max_year": 2026 },

  { "make": "Kia", "model": "Sportage", "category": "Car", "wmi": "U5Y", "vds": "PH81A0", "plant": "L", "min_year": 2016, "max_year": 2026 },
  { "make": "Kia", "model": "Niro", "category": "EV", "wmi": "KNA", "vds": "C881E0", "plant": "5", "min_year": 2016, "max_year": 2026 },
  { "make": "Hyundai", "model": "Tucson", "category": "Car", "wmi": "TMA", "vds": "J381A0", "plant": "J", "min_year": 2015, "max_year": 2026 },
  { "make": "Hyundai", "model": "i10", "category": "Car", "wmi": "NLH", "vds": "A851B0", "plant": "Z", "min_year": 2014, "max_year": 2026 },

  { "make": "Peugeot", "model": "208", "category": "Car", "wmi": "VR3", "vds": "UPHNK0", "plant": "T", "min_year": 2019, "max_year": 2026 },
  { "make": "Peugeot", "model": "3008", "category": "Car", "wmi": "VF3", "vds": "MRHNS0", "plant": "S", "min_year": 2016, "max_year": 2024 },
  { "make": "Renault", "model": "Clio", "category": "Car", "wmi": "VF1", "vds": "RJA006", "plant": "B", "min_year": 2019, "max_year": 2026 },
  { "make": "Dacia", "model": "Sandero", "category": "Car", "wmi": "UU1", "vds": "DJF006", "plant": "A", "min_year": 2021, "max_year": 2026 },

  { "make": "Škoda", "model": "Octavia", "category": "Car", "wmi": "TMB", "vds": "JG7NE0", "plant": "0", "min_year": 2013, "max_year": 2020 },
  { "make": "Škoda", "model": "Octavia", "category": "Car", "wmi": "TMB", "vds": "JR7NX0", "plant": "0", "min_year": 2020, "max_year": 2026 },
  { "make": "SEAT", "model": "Leon", "category": "Car", "wmi": "VSS", "vds": "ZZZ5FZ", "plant": "R", "min_year": 2013, "max_year": 2020 },

  { "make": "Land Rover", "model": "Range Rover Evoque", "category": "Car", "wmi": "SAL", "vds": "ZA2BN0", "plant": "H", "min_year": 2019, "max_year": 2026 },
  { "make": "Land Rover", "model": "Defender", "category": "Car", "wmi": "SALE", "vds": "7EU00", "plant": "2", "min_year": 2020, "max_year": 2026 },
  { "make": "Jaguar", "model": "F-Pace", "category": "Car", "wmi": "SAD", "vds": "CA2BN0", "plant": "A", "min_year": 2016, "max_year": 2026 },

  { "make": "Tesla", "model": "Model 3", "category": "EV", "wmi": "LRW", "vds": "3E7FS0", "plant": "C", "min_year": 2021, "max_year": 2026 },
  { "make": "Tesla", "model": "Model Y", "category": "EV", "wmi": "XP7", "vds": "YGCEK0", "plant": "B", "min_year": 2022, "max_year": 2026 },
  { "make": "MG", "model": "MG4", "category": "EV", "wmi": "LSJ", "vds": "WH4090", "plant": "N", "min_year": 2022, "max_year": 2026 },
  { "make": "MG", "model": "ZS", "category": "Car", "wmi": "LSJ", "vds": "W74090", "plant": "N", "min_year": 2017, "max_year": 2026 }
]

import random, string, re

# UK car registrations are in the format AB 00 ABC. 
# The first two letters represent the region where the car was registered
# The two numbers represent the age identifier. If made between March-August, age is +50
# The last three letters are random.

POSTCODE_TO_DVLA = {
    # Scotland (S)
    "AB": ["SU", "SV", "SW"],
    "DD": ["SP", "SR", "SS", "ST"],
    "DG": ["SA", "SB", "SC", "SD", "SE", "SF", "SG", "SH", "SJ"],
    "EH": ["SK", "SL", "SM", "SN", "SO"],
    "FK": ["SK", "SL", "SM", "SN", "SO"],
    "G":  ["SA", "SB", "SC", "SD", "SE", "SF", "SG", "SH", "SJ"],
    "HS": ["SX", "SY"],
    "IV": ["SX", "SY"],
    "KA": ["SA", "SB", "SC", "SD", "SE", "SF", "SG", "SH", "SJ"],
    "KW": ["SX", "SY"],
    "KY": ["SP", "SR", "SS", "ST"],
    "ML": ["SA", "SB", "SC", "SD", "SE", "SF", "SG", "SH", "SJ"],
    "PA": ["SA", "SB", "SC", "SD", "SE", "SF", "SG", "SH", "SJ"],
    "PH": ["SP", "SR", "SS", "ST", "SX", "SY"],
    "TD": ["SK", "SL", "SM", "SN", "SO"],
    "ZE": ["SX", "SY"],

    # North & North East (N)
    "DH": ["NA", "NB", "NC", "ND", "NE", "NF", "NG", "NH", "NJ", "NK", "NL", "NM", "NN", "NO"],
    "DL": ["NP", "NR", "NS", "NT", "NU", "NV", "NW", "NX", "NY"],
    "NE": ["NA", "NB", "NC", "ND", "NE", "NF", "NG", "NH", "NJ", "NK", "NL", "NM", "NN", "NO"],
    "SR": ["NA", "NB", "NC", "ND", "NE", "NF", "NG", "NH", "NJ", "NK", "NL", "NM", "NN", "NO"],
    "TS": ["NP", "NR", "NS", "NT", "NU", "NV", "NW", "NX", "NY"],

    # North West & Merseyside (M, P)
    "BB": ["PA", "PB", "PC", "PD", "PE", "PF", "PG", "PH", "PJ", "PK", "PL", "PM", "PN", "PO", "PP", "PR", "PS", "PT"],
    "BL": ["MA", "MB", "MC", "MD", "ME", "MF", "MG", "MH", "MJ", "MK", "ML", "MM", "MN", "MO", "MP", "MR", "MS", "MT", "MU", "MV", "MW", "MX", "MY"],
    "CA": ["PU", "PV", "PW", "PX", "PY"],
    "CH": ["DA", "DB", "DC", "DD", "DE", "DF", "DG", "DH", "DJ", "DK"],
    "CW": ["DA", "DB", "DC", "DD", "DE", "DF", "DG", "DH", "DJ", "DK"],
    "FY": ["PA", "PB", "PC", "PD", "PE", "PF", "PG", "PH", "PJ", "PK", "PL", "PM", "PN", "PO", "PP", "PR", "PS", "PT"],
    "IM": ["MN"],  # Isle of Man cross-border / UK-registered imports
    "L":  ["MA", "MB", "MC", "MD", "ME", "MF", "MG", "MH", "MJ", "MK", "ML", "MM", "MN", "MO", "MP", "MR", "MS", "MT", "MU", "MV", "MW", "MX", "MY"],
    "LA": ["PA", "PB", "PC", "PD", "PE", "PF", "PG", "PH", "PJ", "PK", "PL", "PM", "PN", "PO", "PP", "PR", "PS", "PT", "PU", "PV", "PW", "PX", "PY"],
    "M":  ["MA", "MB", "MC", "MD", "ME", "MF", "MG", "MH", "MJ", "MK", "ML", "MM", "MN", "MO", "MP", "MR", "MS", "MT", "MU", "MV", "MW", "MX", "MY"],
    "OL": ["MA", "MB", "MC", "MD", "ME", "MF", "MG", "MH", "MJ", "MK", "ML", "MM", "MN", "MO", "MP", "MR", "MS", "MT", "MU", "MV", "MW", "MX", "MY"],
    "PR": ["PA", "PB", "PC", "PD", "PE", "PF", "PG", "PH", "PJ", "PK", "PL", "PM", "PN", "PO", "PP", "PR", "PS", "PT"],
    "SK": ["MA", "MB", "MC", "MD", "ME", "MF", "MG", "MH", "MJ", "MK", "ML", "MM", "MN", "MO", "MP", "MR", "MS", "MT", "MU", "MV", "MW", "MX", "MY"],
    "WA": ["MA", "MB", "MC", "MD", "ME", "MF", "MG", "MH", "MJ", "MK", "ML", "MM", "MN", "MO", "MP", "MR", "MS", "MT", "MU", "MV", "MW", "MX", "MY"],
    "WN": ["MA", "MB", "MC", "MD", "ME", "MF", "MG", "MH", "MJ", "MK", "ML", "MM", "MN", "MO", "MP", "MR", "MS", "MT", "MU", "MV", "MW", "MX", "MY"],

    # Yorkshire & Humber (Y)
    "BD": ["YA", "YB", "YC", "YD", "YE", "YF", "YG", "YH", "YJ", "YK"],
    "DN": ["YL", "YM", "YN", "YO", "YP", "YR", "YS", "YT", "YU"],
    "HD": ["YA", "YB", "YC", "YD", "YE", "YF", "YG", "YH", "YJ", "YK"],
    "HG": ["YA", "YB", "YC", "YD", "YE", "YF", "YG", "YH", "YJ", "YK"],
    "HU": ["YV", "YW", "YX", "YY"],
    "HX": ["YA", "YB", "YC", "YD", "YE", "YF", "YG", "YH", "YJ", "YK"],
    "LS": ["YA", "YB", "YC", "YD", "YE", "YF", "YG", "YH", "YJ", "YK"],
    "S":  ["YL", "YM", "YN", "YO", "YP", "YR", "YS", "YT", "YU"],
    "WF": ["YA", "YB", "YC", "YD", "YE", "YF", "YG", "YH", "YJ", "YK"],
    "YO": ["YV", "YW", "YX", "YY"],

    # Wales / Cymru (C) & Border (D, H, S)
    "CF": ["CA", "CB", "CC", "CD", "CE", "CF", "CG", "CH", "CJ", "CK", "CL", "CM", "CN", "CO"],
    "LD": ["DL", "DM", "DN", "DO", "DP", "DR", "DS", "DT", "DU", "DV", "DW", "DX", "DY"],
    "LL": ["CW", "CX", "CY"],
    "NP": ["CA", "CB", "CC", "CD", "CE", "CF", "CG", "CH", "CJ", "CK", "CL", "CM", "CN", "CO"],
    "SA": ["CP", "CR", "CS", "CT", "CU", "CV"],
    "SY": ["DL", "DM", "DN", "DO", "DP", "DR", "DS", "DT", "DU", "DV", "DW", "DX", "DY"],

    # Midlands & Severn Valley (B, D, F, K, V)
    "B":  ["BA", "BB", "BC", "BD", "BE", "BF", "BG", "BH", "BJ", "BK", "BL", "BM", "BN", "BO", "BP", "BR", "BS", "BT", "BU", "BV", "BW", "BX", "BY"],
    "CV": ["BA", "BB", "BC", "BD", "BE", "BF", "BG", "BH", "BJ", "BK", "BL", "BM", "BN", "BO", "BP", "BR", "BS", "BT", "BU", "BV", "BW", "BX", "BY"],
    "DE": ["FA", "FB", "FC", "FD", "FE", "FF", "FG", "FH", "FJ", "FK", "FL", "FM", "FN", "FO", "FP"],
    "DY": ["BA", "BB", "BC", "BD", "BE", "BF", "BG", "BH", "BJ", "BK", "BL", "BM", "BN", "BO", "BP", "BR", "BS", "BT", "BU", "BV", "BW", "BX", "BY"],
    "HR": ["VA", "VB", "VC", "VD", "VE", "VF", "VG", "VH", "VJ", "VK", "VL", "VM", "VN", "VO", "VP", "VR", "VS", "VT", "VU", "VV", "VW", "VX", "VY"],
    "LE": ["FA", "FB", "FC", "FD", "FE", "FF", "FG", "FH", "FJ", "FK", "FL", "FM", "FN", "FO", "FP"],
    "LN": ["FR", "FS", "FT", "FU", "FV", "FW", "FX", "FY"],
    "NG": ["FA", "FB", "FC", "FD", "FE", "FF", "FG", "FH", "FJ", "FK", "FL", "FM", "FN", "FO", "FP"],
    "NN": ["KM", "KN", "KO", "KP", "KR", "KS", "KT", "KU", "KV", "KW", "KX", "KY"],
    "ST": ["DA", "DB", "DC", "DD", "DE", "DF", "DG", "DH", "DJ", "DK"],
    "TF": ["DL", "DM", "DN", "DO", "DP", "DR", "DS", "DT", "DU", "DV", "DW", "DX", "DY"],
    "WR": ["VA", "VB", "VC", "VD", "VE", "VF", "VG", "VH", "VJ", "VK", "VL", "VM", "VN", "VO", "VP", "VR", "VS", "VT", "VU", "VV", "VW", "VX", "VY"],
    "WS": ["BA", "BB", "BC", "BD", "BE", "BF", "BG", "BH", "BJ", "BK", "BL", "BM", "BN", "BO", "BP", "BR", "BS", "BT", "BU", "BV", "BW", "BX", "BY"],
    "WV": ["BA", "BB", "BC", "BD", "BE", "BF", "BG", "BH", "BJ", "BK", "BL", "BM", "BN", "BO", "BP", "BR", "BS", "BT", "BU", "BV", "BW", "BX", "BY"],

    # Anglia & Essex (A, E)
    "AL": ["KA", "KB", "KC", "KD", "KE", "KF", "KG", "KH", "KJ", "KK", "KL"],
    "CB": ["AA", "AB", "AC", "AD", "AE", "AF", "AG", "AH", "AJ", "AK", "AL", "AM", "AN"],
    "CM": ["EA", "EB", "EC", "ED", "EE", "EF", "EG", "EH", "EJ", "EK", "EL", "EM", "EN", "EO", "EP", "ER", "ES", "ET", "EU", "EV", "EW", "EX", "EY"],
    "CO": ["EA", "EB", "EC", "ED", "EE", "EF", "EG", "EH", "EJ", "EK", "EL", "EM", "EN", "EO", "EP", "ER", "ES", "ET", "EU", "EV", "EW", "EX", "EY"],
    "IP": ["AV", "AW", "AX", "AY"],
    "LU": ["KA", "KB", "KC", "KD", "KE", "KF", "KG", "KH", "KJ", "KK", "KL"],
    "MK": ["KM", "KN", "KO", "KP", "KR", "KS", "KT", "KU", "KV", "KW", "KX", "KY"],
    "NR": ["AO", "AP", "AR", "AS", "AT", "AU"],
    "PE": ["AA", "AB", "AC", "AD", "AE", "AF", "AG", "AH", "AJ", "AK", "AL", "AM", "AN"],
    "SG": ["KA", "KB", "KC", "KD", "KE", "KF", "KG", "KH", "KJ", "KK", "KL"],
    "SS": ["EA", "EB", "EC", "ED", "EE", "EF", "EG", "EH", "EJ", "EK", "EL", "EM", "EN", "EO", "EP", "ER", "ES", "ET", "EU", "EV", "EW", "EX", "EY"],

    # London (L)
    "BR": ["LU", "LV", "LW", "LX", "LY"],
    "CR": ["LA", "LB", "LC", "LD", "LE", "LF", "LG", "LH", "LJ"],
    "DA": ["LU", "LV", "LW", "LX", "LY"],
    "E":  ["LK", "LL", "LM", "LN", "LO", "LP", "LR", "LS", "LT"],
    "EC": ["LK", "LL", "LM", "LN", "LO", "LP", "LR", "LS", "LT"],
    "EN": ["LK", "LL", "LM", "LN", "LO", "LP", "LR", "LS", "LT"],
    "HA": ["LK", "LL", "LM", "LN", "LO", "LP", "LR", "LS", "LT"],
    "IG": ["EA", "EB", "EC", "ED", "EE", "EF", "EG", "EH", "EJ", "EK", "EL", "EM", "EN", "EO", "EP", "ER", "ES", "ET", "EU", "EV", "EW", "EX", "EY"],
    "KT": ["LA", "LB", "LC", "LD", "LE", "LF", "LG", "LH", "LJ"],
    "N":  ["LK", "LL", "LM", "LN", "LO", "LP", "LR", "LS", "LT"],
    "NW": ["LK", "LL", "LM", "LN", "LO", "LP", "LR", "LS", "LT"],
    "RM": ["EA", "EB", "EC", "ED", "EE", "EF", "EG", "EH", "EJ", "EK", "EL", "EM", "EN", "EO", "EP", "ER", "ES", "ET", "EU", "EV", "EW", "EX", "EY"],
    "SE": ["LU", "LV", "LW", "LX", "LY"],
    "SM": ["LA", "LB", "LC", "LD", "LE", "LF", "LG", "LH", "LJ"],
    "SW": ["LA", "LB", "LC", "LD", "LE", "LF", "LG", "LH", "LJ"],
    "TW": ["LA", "LB", "LC", "LD", "LE", "LF", "LG", "LH", "LJ"],
    "UB": ["LK", "LL", "LM", "LN", "LO", "LP", "LR", "LS", "LT"],
    "W":  ["LK", "LL", "LM", "LN", "LO", "LP", "LR", "LS", "LT"],
    "WC": ["LK", "LL", "LM", "LN", "LO", "LP", "LR", "LS", "LT"],
    "WD": ["KA", "KB", "KC", "KD", "KE", "KF", "KG", "KH", "KJ", "KK", "KL"],

    # South East & Thames Valley (G, H, O, R)
    "BN": ["GP", "GR", "GS", "GT", "GU", "GV", "GW", "GX", "GY"],
    "CT": ["GA", "GB", "GC", "GD", "GE", "GF", "GG", "GH", "GJ", "GK", "GL", "GM", "GN", "GO"],
    "GU": ["RA", "RB", "RC", "RD", "RE", "RF", "RG", "RH", "RJ", "RK", "RL", "RM", "RN", "RO", "RP", "RR", "RS", "RT", "RU", "RV", "RW", "RX", "RY"],
    "HP": ["OA", "OB", "OC", "OD", "OE", "OF", "OG", "OH", "OJ", "OK", "OL", "OM", "ON", "OO", "OP", "OR", "OS", "OT", "OU", "OV", "OW", "OX", "OY"],
    "ME": ["GA", "GB", "GC", "GD", "GE", "GF", "GG", "GH", "GJ", "GK", "GL", "GM", "GN", "GO"],
    "OX": ["OA", "OB", "OC", "OD", "OE", "OF", "OG", "OH", "OJ", "OK", "OL", "OM", "ON", "OO", "OP", "OR", "OS", "OT", "OU", "OV", "OW", "OX", "OY"],
    "PO": ["HK", "HL", "HM", "HN", "HO", "HP", "HR", "HS", "HT", "HU", "HV", "HW", "HX", "HY"],
    "RG": ["RA", "RB", "RC", "RD", "RE", "RF", "RG", "RH", "RJ", "RK", "RL", "RM", "RN", "RO", "RP", "RR", "RS", "RT", "RU", "RV", "RW", "RX", "RY"],
    "RH": ["GP", "GR", "GS", "GT", "GU", "GV", "GW", "GX", "GY"],
    "SL": ["RA", "RB", "RC", "RD", "RE", "RF", "RG", "RH", "RJ", "RK", "RL", "RM", "RN", "RO", "RP", "RR", "RS", "RT", "RU", "RV", "RW", "RX", "RY"],
    "SO": ["HK", "HL", "HM", "HN", "HO", "HP", "HR", "HS", "HT", "HU", "HV", "HW", "HX", "HY"],

    "TN": ["GA", "GB", "GC", "GD", "GE", "GF", "GG", "GH", "GJ", "GK", "GL", "GM", "GN", "GO"],
    # South West & West of England (H, W)
    "BA": ["WM", "WN", "WO", "WP", "WR", "WS", "WT", "WU", "WV", "WW", "WX", "WY"],
    "BH": ["HA", "HB", "HC", "HD", "HE", "HF", "HG", "HH", "HJ"],
    "BS": ["WM", "WN", "WO", "WP", "WR", "WS", "WT", "WU", "WV", "WW", "WX", "WY"],
    "DT": ["HA", "HB", "HC", "HD", "HE", "HF", "HG", "HH", "HJ"],
    "EX": ["WA", "WB", "WC", "WD", "WE", "WF", "WG", "WH", "WJ"],
    "GL": ["VA", "VB", "VC", "VD", "VE", "VF", "VG", "VH", "VJ", "VK", "VL", "VM", "VN", "VO", "VP", "VR", "VS", "VT", "VU", "VV", "VW", "VX", "VY"],
    "PL": ["WA", "WB", "WC", "WD", "WE", "WF", "WG", "WH", "WJ"],
    "SN": ["OA", "OB", "OC", "OD", "OE", "OF", "OG", "OH", "OJ", "OK", "OL", "OM", "ON", "OO", "OP", "OR", "OS", "OT", "OU", "OV", "OW", "OX", "OY"],
    "SP": ["HA", "HB", "HC", "HD", "HE", "HF", "HG", "HH", "HJ"],
    "TA": ["WM", "WN", "WO", "WP", "WR", "WS", "WT", "WU", "WV", "WW", "WX", "WY"],
    "TQ": ["WA", "WB", "WC", "WD", "WE", "WF", "WG", "WH", "WJ"],
    "TR": ["WK", "WL"],
    }

year_codes = {
        2010: "A",
        2011: "B",
        2012: "C",
        2013: "D",
        2014: "E",
        2015: "F",
        2016: "G",
        2017: "H",
        2018: "J",
        2019: "K",
        2020: "L",
        2021: "M",
        2022: "N",
        2023: "P",
        2024: "R",
        2025: "S",
    }

NI_PREFIXES = ["AZ", "BZ", "DZ", "EZ", "FZ", "GZ", "IA", "IB", "IG", "IJ", "IL", "IW", "JI", 
    "LZ", "MZ", "NZ", "OI", "PZ", "RZ", "SZ", "TZ", "UI", "UZ", "VZ", "WZ", "XI", "XZ", "YZ"]
RANDOM_LETTERS = "ABCDEFGHJKLMNOPRSTUVWXYZ"  # Excludes I and Q for GB suffixes


class Car:
    def __init__(self, postcode: str = "SW1A 1AA"):
        self.car = self.ramdom_car()
        self.make = self.car["make"]
        self.model = self.car["model"]
        self.category = self.car["category"]
        self.wmi = self.car["wmi"]
        self.vds = self.car["vds"]
        self.plant = self.car["plant"]
        self.year = random.randint(self.car["min_year"], self.car["max_year"])
        self.vin = self.generate_vin()
        self.plate = self.generate_plate(postcode)
        self.colour = self.generate_colour()

        self.generate()

    def ramdom_car(self):
        """Picks a random car from the CARS list."""
        _car = random.choice(CARS)
        return _car

    def generate_plate(self, postcode: str) -> str:
        """Uses Doe's postcode to generate first two letters of the license plate
        arg reg_year uses random.car() year to generate the age identifying two numbers.
        The last three letters are randomly generated."""

        match = re.match(r"^([A-Z]{1,2})", postcode.strip().upper())
        area = match.group(1) if match else "SW"

        # Handle Northern Ireland ('BT') postcodes separately
        if area == "BT":
            prefix = random.choice(NI_PREFIXES)
            letter3 = random.choice("ABCDEFGHJKLMNPRSTUVWXYZ")
            digits = random.randint(1000, 9999)
            return f"{prefix}{letter3} {digits}"

        # Standard GB post-2001 plate: AB12 CDE
        memory_tag = random.choice(POSTCODE_TO_DVLA.get(area, ["LA", "LB", "LC"]))
        yy = self.year % 100
        age_id = yy if random.choice([True, False]) else yy + 50
        suffix = "".join(random.choices(RANDOM_LETTERS, k=3))

        return f"{memory_tag}{age_id:02d} {suffix}"

    def generate_vin(self) -> str:
        """Generates a realistic VIN for the car.
        The VIN is composed of:
        - WMI (World Manufacturer Identifier): 3 characters
        - VDS (Vehicle Descriptor Section): 6 characters
        - Year code: 1 character (A-Z) (RANDOM)
        - Plant code: 1 character
        - Serial number: 6 digits (RANDOM)"""
        year_code = random.choice(string.ascii_uppercase) #CHANGE THIS!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
        serial_number = ''.join(random.choices(string.digits, k=6))
        return f"{self.wmi}{self.vds}{year_code}{self.plant}{serial_number}"
    
    def generate_colour(self) -> str:
        """Generates a random colour for the car."""
        colours = ["Red", "Blue", "Green", "Black", "White", "Silver", "Grey", "Yellow", "Orange", "Purple"]
        return random.choice(colours)

    def generate(self) -> dict:
        return {
            "colour": self.colour,
            "make": self.make,
            "model": self.model,
            "category": self.category,
            "year": self.year,
            "plate": self.plate,
            "vin": self.vin,
        }

    
if __name__ == "__main__":
    car = Car().generate()
    print(car)