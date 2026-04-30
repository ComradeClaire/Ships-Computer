import random as r

# --------------------------------------------------------------------------------------------
# SHIP STATE
# --------------------------------------------------------------------------------------------

ship = {
    "name": "Beowulf",
    "class": "Free Trader",
    "position": (27, 5),
    "jump": 2,
    "tons": 200,
    "fuel": 44,
    "armed": True,
    "crew": 4,
    "staterooms": 8,
    "cargo_capacity": 100,
    "cargo_used": 0,
    "credits": 500000,
    "maintenance": 2500,
    "mortgage": 20000
}

crew = {
    "broker_skill": 2,
    "carouse_skill": 3,
    "streetwise_skill": 1,
    "steward_skill": 1,
    "naval_rank": 2,
    "scout_rank": 2,
    "soc_dm": 1,
    "crew_wages": 30000
}

financials = {
    "mortgage_due": 0,
    "derelict_months_mort": 0,
    "maintenance_due": 0,
    "derelict_months_maint": 0,
    "crew_wages_due": 0,
    "derelict_months_crew": 0,
}

cargo = []

current_week = 1  # abstract time counter

# --------------------------------------------------------------------------------------------
# TIME CONTROL
# --------------------------------------------------------------------------------------------

def advance_week():
    global current_week

    current_week += 1
    weekly_fuel_burn()

    if current_week % 4 == 0:
        process_monthly_accrual()
        pay_expenses()
        accrue_dereliction()

def wait_in_system():
    advance_week()
    return "A Week passes in-system."

def process_monthly_accrual():
    financials["mortgage_due"] += ship["mortgage"]
    financials["maintenance_due"] += ship["maintenance"]
    financials["crew_wages_due"] += crew["crew_wages"]

def pay_expenses():
    total = (
        financials["mortgage_due"] + 
        financials["maintenance_due"] + 
        financials["crew_wages_due"]
        )
    
    if ship["credits"] < total:
        return "Insufficient credits to pay all obligations."
    
    ship["credits"] -= total

    financials["mortgage_due"] = 0
    financials["maintenance_due"] = 0
    financials["crew_wages_due"] = 0
    financials["derelict_months_mort"] = 0
    financials["derelict_months_maint"] = 0
    financials["derelict_months_crew"] = 0

    return f"Paid all expenses: Cr{total}"

def accrue_dereliction():
    if financials["mortgage_due"] > 0:
        financials["derelict_months_mort"] += 1
    else:
        financials["derelict_months_mort"] = 0
    if financials["maintenance_due"] > 0:
        financials["derelict_months_maint"] += 1
    else:
        financials["derelict_months_maint"] = 0
    if financials["crew_wages_due"] > 0:
        financials["derelict_months_crew"] += 1
    else:
        financials["derelict_months_crew"] = 0

# --------------------------------------------------------------------------------------------
# FINANCIAL CONTROLS
# --------------------------------------------------------------------------------------------



# --------------------------------------------------------------------------------------------
# FUEL CONTROLS
# --------------------------------------------------------------------------------------------

def weekly_fuel_burn():
    ship["fuel"] -= ship["tons"] * 0.005

def jump_fuel_burn(destination):
    distance = hex_distance(ship["position"], destination)
    ship["fuel"] -= ship["tons"] * .1 * distance

# --------------------------------------------------------------------------------------------
# HEX LOGIC
# --------------------------------------------------------------------------------------------

def hex_distance(a, b):
    (q1, r1) = a
    (q2, r2) = b

    x1, z1 = q1, r1
    y1 = -x1 - z1

    x2, z2 = q2, r2
    y2 = -x2 - z2

    return max(abs(x1 - x2), abs(y1 - y2), abs(z1 - z2))


def get_reachable_systems():
    results = []

    for coords, system in hex_map.items():
        if system:
            d = hex_distance(ship["position"], coords)
            if d <= ship["jump"]:
                results.append((coords, system, d))

    return results


def jump_to(destination):
    global current_week

    if destination not in hex_map:
        return "Invalid destination."

    distance = hex_distance(ship["position"], destination)

    if distance > ship["jump"]:
        return "Out of range."

    jump_fuel_burn(destination)
    ship["position"] = destination
    
    advance_week()
    
    return f"Arrived at {hex_map[destination]["name"]}"

def get_systems_within_range(origin, max_range):
    results = []

    for coords, system in hex_map.items():
        if not system or not system.get("name"):
            continue
        
        if hex_distance(origin, coords) <= max_range:
            results.append((coords, system))

    return results

# --------------------------------------------------------------------------------------------
# DICE ROLLS
# --------------------------------------------------------------------------------------------

def roll_d6():
    return r.randint(1, 6)

def roll_2d6():
    return r.randint(1, 6) + r.randint(1, 6)

def roll_3d6():
    return r.randint(1, 6) + r.randint(1, 6) + r.randint(1, 6)

def roll_d66():
    tens = r.randint(1, 6)
    ones = r.randint(1, 6)
    return f"{tens}{ones}"

def roll_supply(index):
    if index in ("11", "12", "13"):
        return (r.randint(1,6) + r.randint(1,6)) * 10
    elif index in ("14", "15", "16"):
        return (r.randint(1,6) + r.randint(1,6)) * 20
    elif index in ("32", "35", "42", "44", "45", "62", "63", "64"):
        return r.randint(1,6)
    elif index in ("21", "22", "23", "24", "25", "26", "31", "36", "46", "61", "65"):
        return r.randint(1,6) * 5
    elif index in ("33", "34", "41", "43", "51", "54", "56"):
        return r.randint(1,6) * 10
    elif index in ("52", "53", "55"):
        return r.randint(1,6) * 20
    else:
        return 1
    
# --------------------------------------------------------------------------------------------
# MARKET GENERATION (PER SYSTEM + TIME SNAPSHOT)
# --------------------------------------------------------------------------------------------

def generate_market(system, week):
    r.seed(system["name"] + str(week))

    market = {}

    for g in trade_goods:

        if not any(code in system["trade_codes"] for code in g["availability"]):
            continue

        supply = roll_supply(g["index"])

        buy_mod = 0
        sell_mod = 0

        price_roll = roll_3d6()

        for code in system["trade_codes"]:
            buy_mod += g.get("purchase_mod", {}).get(code, 0)
            sell_mod += g.get("sale_mod", {}).get(code, 0)

        market[g["name"]] = {
            "base_price": g["base_price"],
            "tons": supply,
            "buy_mod": buy_mod,
            "sell_mod": sell_mod,
            "price_roll": price_roll
        }
    
    num_extra = roll_d6()

    for _ in range(num_extra):
        roll = roll_d66()

        if roll not in goods_by_index:
            continue

        g = goods_by_index[roll]

        supply = roll_supply(g["index"])

        buy_mod = 0
        sell_mod = 0

        price_roll = roll_3d6()

        for code in system["trade_codes"]:
            buy_mod += g.get("purchase_mod", {}).get(code, 0)
            sell_mod += g.get("sale_mod", {}).get(code, 0)

        if g["name"] in market:
            market[g["name"]]["tons"] += supply
        else:
            market[g["name"]] = {
            "base_price": g["base_price"],
            "tons": supply,
            "buy_mod": buy_mod,
            "sell_mod": sell_mod,
            "price_roll": price_roll
        }

        

    return market

def get_current_market():
    system = hex_map[ship["position"]]
    key = (system["name"], current_week)

    if key in market_cache:
        return market_cache[key]
    
    market = generate_market(system, current_week)
    market_cache[key] = market

    return market

def get_sell_matrix():
    system = hex_map[ship["position"]]
    key = (system["name"], current_week)

    if key in sell_matrix_cache:
        return sell_matrix_cache[key]
    
    matrix = {}

    for g in trade_goods:

        price_roll = roll_3d6()

        buy_mod = 0
        sell_mod = 0

        for code in system["trade_codes"]:
            buy_mod += g.get("purchase_mod", {}).get(code, 0)
            sell_mod += g.get("sale_mod", {}).get(code, 0)
        
        unit_price = compute_sell_price(
            g["base_price"],
            crew["broker_skill"],
            buy_mod,
            sell_mod,
            price_roll
        )

        matrix[g["name"]] = {
            "base_price": g["base_price"],
            "price_roll": price_roll,
            "buy_mod": buy_mod,
            "sell_mod": sell_mod,
            "unit_price": unit_price

        }
    sell_matrix_cache[key] = matrix

    return matrix

market_cache = {}
sell_matrix_cache = {}

# --------------------------------------------------------------------------------------------
# PRICE MODEL
# --------------------------------------------------------------------------------------------

def compute_buy_price(base_price, broker_skill, buy_mod, sell_mod, price_roll):

    roll = price_roll + broker_skill + buy_mod - sell_mod

    if roll < 0:
        price = base_price * 2
    elif roll == 0:
        price = base_price * 1.75
    elif roll == 1:
        price = base_price * 1.5
    elif roll == 2:
        price = base_price * 1.35
    elif 2 < roll < 23:
        price = base_price * (0.30 + (0.05 * (22 - roll)))
    else:
        price = base_price * 0.25

    return price

def compute_sell_price(base_price, broker_skill, buy_mod, sell_mod, price_roll):

    roll = price_roll + broker_skill - buy_mod + sell_mod

    if roll < 0:
        price = base_price * 0.3
    elif roll == 0:
        price = base_price * 0.4
    elif 0 < roll < 11:
        price = base_price * (0.4 + (0.05 * roll))
    elif 10 < roll < 23:
        price = base_price * (0.45 + (0.05 * roll))
    else:
        price = base_price * 1.6

    return price

# --------------------------------------------------------------------------------------------
# TRADE INTERFACE
# --------------------------------------------------------------------------------------------

def get_available_goods():
    market = get_current_market()
    goods = []

    for name, data in market.items():

        price = compute_buy_price(
            data["base_price"],
            crew["broker_skill"],
            data["buy_mod"],
            data["sell_mod"],
            data["price_roll"]
        )

        goods.append({
            "name": name,
            "tons": data["tons"],
            "price": price
        })

    return goods

def buy_good(good_name, tons):
    market = get_current_market()

    if good_name not in market:
        return "Good not available in this system."
    
    data = market[good_name]

    if tons <= 0:
        return "Invalid tonnage."
    
    if tons > data["tons"]:
        return "Not enough supply in market."
    
    if ship["cargo_used"] + tons > ship["cargo_capacity"]:
        return "Insufficient cargo space."
    
    unit_price = compute_buy_price(
        data["base_price"],
        crew["broker_skill"],
        data["buy_mod"],
        data["sell_mod"],
        data["price_roll"]
    )

    total_cost = unit_price * tons

    if ship["credits"] < total_cost:
        return "Insufficient credits."
    
    ship["credits"] -= total_cost
    ship["cargo_used"] += tons
    market[good_name]["tons"] -= tons
            
    cargo.append({
        "name": good_name,
        "tons": tons,
        "unit_price": unit_price,
        "origin_system": ship["position"],
        "week_acquired": current_week
    })

    return f"Purchased {tons} tons of {good_name} at Cr{unit_price:.2f}/ton (total Cr{total_cost:.2f})"

def generate_cargo_manifest():
    system = hex_map[ship["position"]]
    sell_matrix = get_sell_matrix()

    manifest = []

    for item in cargo:
        name = item["name"]

        if name not in sell_matrix:
            continue

        pricing = sell_matrix[name]

        manifest.append({
            "name": name,
            "tons": item["tons"],
            "unit_price": pricing["unit_price"],
            "total_value": pricing["unit_price"] * item["tons"]
        })

    return manifest

def sell_good(good_name, tons):
    system = hex_map[ship["position"]]
    sell_matrix = get_sell_matrix()

    if good_name not in sell_matrix:
        return "This good cannot be sold here."
    
    for item in cargo:
        if item["name"] == good_name:
            break

    else:
        return "You do not have this good."
    
    if tons <= 0:
        return "Invalid tonnage."
    
    if tons > item["tons"]:
        return "Not enough cargo."
    
    unit_price = sell_matrix[good_name]["unit_price"]
    total_gain = unit_price * tons

    item["tons"] -= tons
    ship["credits"] += total_gain
    ship["cargo_used"] -= tons

    if item["tons"] == 0:
        cargo.remove(item)

    return f"Sold {tons}t of {good_name} for Cr{total_gain:.0f}"

# --------------------------------------------------------------------------------------------
# FREIGHT
# --------------------------------------------------------------------------------------------

def generate_traffic_dm(system, current_week):
    key = (system["name"], current_week)

    if key in traffic_dm_cache:
        return traffic_dm_cache[key]
    
    uwp = system["uwp"]
    trade = system["trade_codes"]

    crew_effect = max(crew["broker_skill"], crew["streetwise_skill"])
    crew_effect += roll_2d6()
    crew_dm = 8 - crew_effect

    pop_digit = uwp[4]

    if pop_digit == "1":
        pop_effect = -4
    elif pop_digit in ("6", "7"):
        pop_effect = 2
    elif pop_digit in ("8", "9", "A"):
        pop_effect = 4
    else:
        pop_effect = 0

    starport = uwp[0]

    starport_effect = {
        "A": 2,
        "B": 1,
        "E": -1,
        "X": -3
    }.get(starport, 0)

    tech = uwp[8]

    if tech in ("8", "9", "A", "B", "C", "D", "E", "F", "G"):
        tech_effect = 2
    elif tech == "7":
        tech_effect = 0
    else:
        tech_effect = -1

    zone_effect = 0
    if "Rz" in trade:
        zone_effect = -6
    elif "Az" in trade:
        zone_effect = -2

    dm = crew_dm + pop_effect + starport_effect + tech_effect + zone_effect

    traffic_dm_cache[key] = dm
    return dm

traffic_dm_cache = {}

def generate_cargo(system, current_week):

    key = (system["name"], current_week)

    if key in freight_cache:
        return freight_cache[key]
    
    dm = generate_traffic_dm(system, current_week)

    freight = {
        "incidental": generate_cargo_by_tier(system, current_week, dm, "incidental"),
        "minor": generate_cargo_by_tier(system, current_week, dm, "minor"),
        "major": generate_cargo_by_tier(system, current_week, dm, "major")
    }

    freight_cache[key] = freight
    return freight

cargo_tiers = {
    "incidental": {
        "dm_mod": 2,
        "ton_multiplier": 1,
        "label": "Incidental Cargo"
    },
    "minor": {
        "dm_mod": 0,
        "ton_multiplier": 5,
        "label": "Minor Cargo"
    },
    "major": {
        "dm_mod": -4,
        "ton_multiplier": 10,
        "label": "Major Cargo"
    }
}

def compute_cargo_count(first_roll):
    if first_roll <= 1:
        return 0
    elif first_roll <= 3:
        return roll_d6()
    elif first_roll <= 5:
        return roll_2d6()
    elif first_roll <= 8:
        return roll_3d6()
    elif first_roll <= 11:
        return roll_d6() + roll_3d6()
    elif first_roll <= 14:
        return roll_2d6() + roll_3d6()
    elif first_roll <= 16:
        return roll_3d6() + roll_3d6()
    elif first_roll == 17:
        return roll_d6() + roll_3d6() + roll_3d6()
    elif first_roll == 18:
        return roll_2d6() + roll_3d6() + roll_3d6()
    elif first_roll == 19:
        return roll_3d6() + roll_3d6() + roll_3d6()
    else:
        return roll_d6() + roll_3d6() + roll_3d6() + roll_3d6()
    
def generate_cargo_by_tier(system, current_week, dm, tier):

    config = cargo_tiers[tier]

    first_roll = roll_2d6() + dm + config["dm_mod"]
    count = compute_cargo_count(first_roll)

    nearby = get_systems_within_range(ship["position"], 6)
    if not nearby:
        return []

    cargo_lots = []

    for i in range(count):
        dest_coords, dest_system = r.choice(nearby)

        cargo_lots.append({
            "type": config["label"],
            "tier": tier,
            "lot": i + 1,
            "tons": r.randint(1, 6) * config["ton_multiplier"],
            "origin": system["name"],
            "destination": dest_system["name"],
            "destination_coords": dest_coords,
            "week": current_week
        })

    return cargo_lots

freight_cache = {}

def traffic_to_mail_dm(traffic_dm):
    if traffic_dm <= -10:
        return -2
    elif -9 <= traffic_dm <= -5:
        return -1
    elif -4 <= traffic_dm <= 4:
        return 0
    elif 5 <= traffic_dm <= 9:
        return 1
    else:
        return 2
    
def compute_mail_dm(system, crew, ship, traffic_dm):
    dm = traffic_to_mail_dm(traffic_dm)

    # Ship condition
    if ship.get("armed", False):
        dm += 2

    if crew["naval_rank"] > crew["scout_rank"]:
        dm += crew["naval_rank"]
    else:
        dm += crew["scout_rank"] 
    dm += crew["soc_dm"]

    tech = system["uwp"][8]
    if tech in ("0", "1", "2", "3", "4", "5"):
        dm -= 4

    return dm

def check_mail_available(system, crew, ship, current_week):
    key = (system["name"], current_week, "mail")

    if key in mail_cache:
        return mail_cache[key]

    traffic_dm = generate_traffic_dm(system, current_week)
    mail_dm = compute_mail_dm(system, crew, ship, traffic_dm)

    roll = roll_2d6() + mail_dm

    if roll >= 12:
        containers = roll_d6()
        result = {
            "available": True,
            "containers": containers,
            "tons": containers * 5,
            "pay_per_container": 25000,
            "total_pay": containers * 25000
        }
    else:
        result = {"available": False}

    mail_cache[key] = result
    return result

mail_cache = {}

# --------------------------------------------------------------------------------------------
# TRADE GOODS (STATIC DATA ONLY)
# --------------------------------------------------------------------------------------------

trade_goods = [
    {
        "index": "11",
        "name": "Common Electronics",
        "availability": ["Ag", "As", "Ba", "De", "Fl", "Ga", "Hi", "Ht", "Ic", "In", "Lo", "Lt", "Na", "Ni", "Po", "Ri", "Va", "Wa"],
        "base_price": 20000,
        "purchase_mod": {"In": 2, "Ht": 3, "Ri": 1},
        "sale_mod": {"Ni": 2, "Lt": 1, "Po": 1},
    },
    {
        "index": "12",
        "name": "Common Industrial Goods",
        "availability": ["Ag", "As", "Ba", "De", "Fl", "Ga", "Hi", "Ht", "Ic", "In", "Lo", "Lt", "Na", "Ni", "Po", "Ri", "Va", "Wa"],
        "base_price": 10000,
        "purchase_mod": {"Na": 2, "In": 5},
        "sale_mod": {"Ni": 3, "Ag": 2},
    },
    {
        "index": "13",
        "name": "Common Manufactured Goods",
        "availability": ["Ag", "As", "Ba", "De", "Fl", "Ga", "Hi", "Ht", "Ic", "In", "Lo", "Lt", "Na", "Ni", "Po", "Ri", "Va", "Wa"],
        "base_price": 20000,
        "purchase_mod": {"Na": 2, "In": 5},
        "sale_mod": {"Ni": 3, "Hp": 2},
    },
    {
        "index": "14",
        "name": "Common Raw Materials",
        "availability": ["Ag", "As", "Ba", "De", "Fl", "Ga", "Hi", "Ht", "Ic", "In", "Lo", "Lt", "Na", "Ni", "Po", "Ri", "Va", "Wa"],
        "base_price": 5000,
        "purchase_mod": {"Ag": 3, "Ga": 2},
        "sale_mod": {"In": 2, "Po": 2},
    },
    {
        "index": "15",
        "name": "Common Consumables",
        "availability": ["Ag", "As", "Ba", "De", "Fl", "Ga", "Hi", "Ht", "Ic", "In", "Lo", "Lt", "Na", "Ni", "Po", "Ri", "Va", "Wa"],
        "base_price": 500,
        "purchase_mod": {"Ag": 3, "Wa": 2, "Ga": 1, "As": -4},
        "sale_mod": {"As": 1, "Fl": 1, "Ic": 1, "Hp": 1},
    },
    {
        "index": "16",
        "name": "Common Ore",
        "availability": ["Ag", "As", "Ba", "De", "Fl", "Ga", "Hi", "Ht", "Ic", "In", "Lo", "Lt", "Na", "Ni", "Po", "Ri", "Va", "Wa"],
        "base_price": 1000,
        "purchase_mod": {"As": 4},
        "sale_mod": {"In": 3, "Ni": 1},
    },
    {
        "index": "21",
        "name": "Advanced Electronics",
        "availability": ["In", "Ht"],
        "base_price": 100000,
        "purchase_mod": {"In": 2, "Ht": 3},
        "sale_mod": {"Ni": 1, "Ri": 2, "As": 3},
    },
    {
        "index": "22",
        "name": "Advanced Machine Parts",
        "availability": ["In", "Ht"],
        "base_price": 75000,
        "purchase_mod": {"In": 2, "Ht": 1},
        "sale_mod": {"Ni": 1, "As": 2},
    },
    {
        "index": "23",
        "name": "Advanced Manufactured Goods",
        "availability": ["In", "Ht"],
        "base_price": 100000,
        "purchase_mod": {"In": 1},
        "sale_mod": {"Hp": 1, "Ri": 2},
    },
    {
        "index": "24",
        "name": "Advanced Weapons",
        "availability": ["In", "Ht"],
        "base_price": 150000,
        "purchase_mod": {"Ht": 2},
        "sale_mod": {"Po": 1, "Az": 2, "Rz": 4},
    },
    {
        "index": "25",
        "name": "Advanced Vehicles",
        "availability": ["In", "Ht"],
        "base_price": 180000,
        "purchase_mod": {"Ht": 2},
        "sale_mod": {"As": 2, "Ri": 2},
    },
    {
        "index": "26",
        "name": "Biochemicals",
        "availability": ["Ag", "Wa"],
        "base_price": 50000,
        "purchase_mod": {"Ag": 1, "Wa": 2},
        "sale_mod": {"In": 2},
    },
    {
        "index": "31",
        "name": "Crystals and Gems",
        "availability": ["As", "De", "Ic"],
        "base_price": 20000,
        "purchase_mod": {"As": 2, "De": 1, "Ic": 1},
        "sale_mod": {"In": 3, "Ri": 2},
    },
    {
        "index": "32",
        "name": "Cybernetics",
        "availability": ["Ht"],
        "base_price": 250000,
        "purchase_mod": {"Ht": 1},
        "sale_mod": {"As": 1, "Ic": 1, "Ri": 2},
    },
    {
        "index": "33",
        "name": "Live Animals",
        "availability": ["Ag", "Ga"],
        "base_price": 10000,
        "purchase_mod": {"Ag": 2},
        "sale_mod": {"Lp": 3},
    },
    {
        "index": "34",
        "name": "Luxury Consumables",
        "availability": ["Ag", "Ga", "Wa"],
        "base_price": 20000,
        "purchase_mod": {"Ag": 2, "Wa": 1},
        "sale_mod": {"Ri": 2, "Hp": 2},
    },
    {
        "index": "35",
        "name": "Luxury Goods",
        "availability": ["Hp"],
        "base_price": 200000,
        "purchase_mod": {"Hp": 1},
        "sale_mod": {"Ri": 4},
    },
    {
        "index": "36",
        "name": "Medical Supplies",
        "availability": ["Ht", "Hp"],
        "base_price": 50000,
        "purchase_mod": {"Ht": 2},
        "sale_mod": {"In": 2, "Po": 1, "Ri": 1},
    },
    {
        "index": "41",
        "name": "Petrochemicals",
        "availability": ["De", "Fl", "Ic", "Wa"],
        "base_price": 10000,
        "purchase_mod": {"De": 2},
        "sale_mod": {"In": 2, "Ag": 1, "Lt": 2},
    },
    {
        "index": "42",
        "name": "Pharmaceuticals",
        "availability": ["As", "De", "Hp", "Wa"],
        "base_price": 100000,
        "purchase_mod": {"As": 2, "Hp": 1},
        "sale_mod": {"Ri": 2, "Ni": 1},
    },
    {
        "index": "43",
        "name": "Polymers",
        "availability": ["In"],
        "base_price": 7000,
        "purchase_mod": {"In": 1},
        "sale_mod": {"Ri": 2, "Ni": 1},
    },
    {
        "index": "44",
        "name": "Precious Metals",
        "availability": ["As", "De", "Ic", "Fl"],
        "base_price": 50000,
        "purchase_mod": {"As": 3, "De": 1, "Ic": 2},
        "sale_mod": {"Ri": 3, "In": 2, "Ht": 2},
    },
    {
        "index": "45",
        "name": "Radioactives",
        "availability": ["As", "De", "Lp"],
        "base_price": 1000000,
        "purchase_mod": {"As": 2, "Lp": 2},
        "sale_mod": {"In": 3, "Ht": 1, "Ni": -2, "Ag": -3},
    },
    {
        "index": "46",
        "name": "Robots",
        "availability": ["In"],
        "base_price": 400000,
        "purchase_mod": {"In": 1},
        "sale_mod": {"Ag": 2, "Ht": 1},
    },
    {
        "index": "51",
        "name": "Spices",
        "availability": ["Ga", "De", "Wa"],
        "base_price": 6000,
        "purchase_mod": {"De": 2},
        "sale_mod": {"Hp": 2, "Ri": 3, "Po": 3},
    },
    {
        "index": "52",
        "name": "Textiles",
        "availability": ["Ag", "Ni"],
        "base_price": 3000,
        "purchase_mod": {"Ag": 7},
        "sale_mod": {"Hp": 3, "Na": 2},
    },
    {
        "index": "53",
        "name": "Uncommon Ore",
        "availability": ["As", "Ic"],
        "base_price": 5000,
        "purchase_mod": {"As": 4},
        "sale_mod": {"In": 3, "Ni": 1},
    },
    {
        "index": "54",
        "name": "Uncommon Raw Materials",
        "availability": ["Ag", "De", "Wa"],
        "base_price": 20000,
        "purchase_mod": {"Ag": 2, "Wa": 1},
        "sale_mod": {"In": 2, "Ht": 1},
    },
    {
        "index": "55",
        "name": "Wood",
        "availability": ["Ag", "Ga"],
        "base_price": 1000,
        "purchase_mod": {"Ag": 6},
        "sale_mod": {"Ri": 2, "In": 1},
    },
    {
        "index": "56",
        "name": "Vehicles",
        "availability": ["In", "Ht"],
        "base_price": 15000,
        "purchase_mod": {"In": 2, "Ht": 1},
        "sale_mod": {"Ni": 2, "Hp": 1},
    },
    {
        "index": "61",
        "name": "Illegal Biochemicals",
        "availability": ["Ag", "Wa"],
        "base_price": 50000,
        "purchase_mod": {"Wa": 2},
        "sale_mod": {"In": 6},
    },
    {
        "index": "62",
        "name": "Illegal Cybernetics",
        "availability": ["Ht"],
        "base_price": 250000,
        "purchase_mod": {"Ht": 1},
        "sale_mod": {"As": 4, "Ic": 4, "Ri": 8, "Az": 6, "Rz": 6},
    },
    {
        "index": "63",
        "name": "Illegal Drugs",
        "availability": ["As", "De", "Hp", "Wa"],
        "base_price": 100000,
        "purchase_mod": {"As": 1, "De": 1, "Ga": 1, "Wa": 1},
        "sale_mod": {"Ri": 6, "Hp": 6},
    },
    {
        "index": "64",
        "name": "Illegal Luxuries",
        "availability": ["Ag", "Ga", "Wa"],
        "base_price": 50000,
        "purchase_mod": {"Ag": 2, "Wa": 1},
        "sale_mod": {"Ri": 6, "Hp": 4},
    },
    {
        "index": "65",
        "name": "Illegal Weapons",
        "availability": ["In", "Ht"],
        "base_price": 150000,
        "purchase_mod": {"Ht": 2},
        "sale_mod": {"Po": 6, "Az": 8, "Rz": 10},
    },
    {
        "index": "66",
        "name": "Exotics",
        "availability": [],
        "base_price": 0,
        "purchase_mod": {},
        "sale_mod": {},
    },
]

goods_by_index = {g["index"]: g for g in trade_goods}