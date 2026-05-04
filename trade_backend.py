import random as r
import json
import uuid

# --------------------------------------------------------------------------------------------
# SHIP STATE
# --------------------------------------------------------------------------------------------

STATE = {
    "ship": {
        "name": "Beowulf",
        "class": "Free Trader",
        "tech_level": 12,
        "position": (27, 5),
        "jump": 2,
        "tons": 200,
        "fuel": 44,
        "armed": True,
        "crew": 4,
        "berths": 16,
        "berths_used": 4,
        "low_berths": 4,
        "low_berths_used": 0,
        "cargo_capacity": 100,
        "cargo_used": 0,
        "credits": 500000,
        "maintenance": 2500,
        "mortgage": 20000
    },

    "crew": {
        "broker_skill": 2,
        "carouse_skill": 3,
        "streetwise_skill": 1,
        "steward_skill": 1,
        "medic_skill": 2,
        "naval_rank": 2,
        "scout_rank": 2,
        "soc_dm": 1,
        "crew_wages": 30000
    },

    "financials": {
        "mortgage_due": 0,
        "derelict_months_mort": 0,
        "maintenance_due": 0,
        "derelict_months_maint": 0,
        "crew_wages_due": 0,
        "derelict_months_crew": 0,
    },

    "cargo": [],
    "contracts": [],
    "passengers": [],
    "cargo_reservations": [],
    "current_week": 1,

    "caches": {
        "market": {},
        "sell_matrix": {},
        "traffic_dm": {},
        "freight": {},
        "mail": {},
        "passenger_dm": {},
        "passengers": {}
    }
}

def S(): return STATE["ship"]
def C(): return STATE["crew"]
def F(): return STATE["financials"]
def G(): return STATE["cargo"]
def N(): return STATE["contracts"]
def P(): return STATE["passengers"]
def R(): return STATE["cargo_reservations"]
def CACHE(): return STATE["caches"]

# --------------------------------------------------------------------------------------------
# SAVE / LOAD
# --------------------------------------------------------------------------------------------

def save_game(filename="save.json"):
    with open(filename, "w") as f:
        json.dump(STATE, f, indent=2)

def load_game(filename="save.json"):
    global STATE

    with open(filename, "r") as f:
        STATE = json.load(f)

    STATE["ship"]["position"] = tuple(STATE["ship"]["position"])

def make_key(*args):
    return "|".join(str(a) for a in args)

# --------------------------------------------------------------------------------------------
# CARGO CONTROL
# --------------------------------------------------------------------------------------------

def recalc_cargo_used():
    reserved = sum(r.get("tons", 0) for r in S().get("cargo_reservations", []))
    cargo = sum(i.get("tons", 0) for i in STATE["cargo"])
    S()["cargo_used"] = reserved + cargo


def reserve_cargo(contract_type, tons, contract_id):
    S().setdefault("cargo_reservations", [])
    S()["cargo_reservations"].append({
        "type": contract_type,
        "tons": tons,
        "contract_id": contract_id
    })
    recalc_cargo_used()


def release_cargo(contract_id):
    S()["cargo_reservations"] = [
        r for r in S().get("cargo_reservations", [])
        if r["contract_id"] != contract_id
    ]
    recalc_cargo_used()

# --------------------------------------------------------------------------------------------
# TIME CONTROL
# --------------------------------------------------------------------------------------------

def advance_week():
    STATE["current_week"] += 1

    weekly_fuel_burn()
    clear_market_caches()
    weekly_market_generator()

    for p in STATE["passengers"]:
        p["weeks_in_transit"] = p.get("weeks_in_transit", 0)
        p["weeks_in_transit"] += 1

    if STATE["current_week"] % 4 == 0:
        process_monthly_accrual()
        pay_expenses()
        accrue_dereliction()

def wait_in_system():
    advance_week()
    return "A Week passes in-system."

def process_monthly_accrual():
    F()["mortgage_due"] += S()["mortgage"]
    F()["maintenance_due"] += S()["maintenance"]
    F()["crew_wages_due"] += C()["crew_wages"]

def accrue_dereliction():
    if F()["mortgage_due"]:
        F()["derelict_months_mort"] += 1
    else:
        F()["derelict_months_mort"] = 0

    if F()["maintenance_due"]:
        F()["derelict_months_maint"] += 1
    else:
        F()["derelict_months_maint"] = 0

    if F()["crew_wages_due"]:
        F()["derelict_months_crew"] += 1
    else:
        F()["derelict_months_crew"] = 0

def pay_expenses():
    total = (
        F()["mortgage_due"] +
        F()["maintenance_due"] +
        F()["crew_wages_due"]
    )

    if S()["credits"] < total:
        return "Insufficient credits."

    S()["credits"] -= total

    F()["mortgage_due"] = 0
    F()["maintenance_due"] = 0
    F()["crew_wages_due"] = 0

    F()["derelict_months_mort"] = 0
    F()["derelict_months_maint"] = 0
    F()["derelict_months_crew"] = 0

    return f"Paid Cr{total}"

def clear_market_caches():
    CACHE()["market"] = {}
    CACHE()["sell_matrix"] = {}
    CACHE()["traffic_dm"] = {}
    CACHE()["freight"] = {}
    CACHE()["mail"] = {}

def weekly_market_generator():
    get_current_market()
    get_sell_matrix()
    generate_traffic_dm(hex_map[S()["position"]], STATE["current_week"])
    generate_cargo(hex_map[S()["position"]], STATE["current_week"])
    check_mail_available(hex_map[S()["position"]], C(), S(), STATE["current_week"])

# --------------------------------------------------------------------------------------------
# FINANCIAL CONTROLS
# --------------------------------------------------------------------------------------------



# --------------------------------------------------------------------------------------------
# FUEL CONTROLS
# --------------------------------------------------------------------------------------------

def weekly_fuel_burn():
    burn = S()["tons"] * 0.005
    S()["fuel"] = max(0, S()["fuel"] - burn)

def jump_fuel_burn(destination):
    distance = hex_distance(S()["position"], destination)
    burn = S()["tons"] * 0.1 * distance
    S()["fuel"] = max(0, S()["fuel"] - burn)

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
            d = hex_distance(S()["position"], coords)
            if d <= S()["jump"]:
                results.append((coords, system, d))

    return results


def jump_to(destination):
    if destination not in hex_map:
        return "Invalid destination."

    distance = hex_distance(S()["position"], destination)

    if distance > S()["jump"]:
        return "Out of range."

    required = S()["tons"] * 0.1 * distance
    if S()["fuel"] < required:
        return "Insufficient fuel."
    
    jump_fuel_burn(destination)
    S()["position"] = destination

    advance_week()
    delivered_freight = deliver_freight()
    delivered_mail = deliver_mail()

    return f"Arrived at {hex_map[destination]['name']}"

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

def roll_d6(): return r.randint(1, 6)
def roll_2d6(): return roll_d6() + roll_d6()
def roll_3d6(): return roll_d6() + roll_d6() + roll_d6()

def roll_d66():
    return f"{r.randint(1,6)}{r.randint(1,6)}"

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
    system = hex_map[S()["position"]]
    key = make_key(system["name"], STATE["current_week"])

    if key in CACHE()["market"]:
        return CACHE()["market"][key]

    market = generate_market(system, STATE["current_week"])
    CACHE()["market"][key] = market
    return market

def get_sell_matrix():
    system = hex_map[S()["position"]]
    key = make_key(system["name"], STATE["current_week"])

    if key in CACHE()["sell_matrix"]:
        return CACHE()["sell_matrix"][key]

    matrix = {}

    for g in trade_goods:
        price_roll = roll_3d6()

        buy_mod = sell_mod = 0
        for code in system["trade_codes"]:
            buy_mod += g.get("purchase_mod", {}).get(code, 0)
            sell_mod += g.get("sale_mod", {}).get(code, 0)

        matrix[g["name"]] = {
            "unit_price": compute_sell_price(
                g["base_price"],
                C()["broker_skill"],
                buy_mod,
                sell_mod,
                price_roll
            )
        }

    CACHE()["sell_matrix"][key] = matrix
    return matrix

# --------------------------------------------------------------------------------------------
# PRICE MODEL
# --------------------------------------------------------------------------------------------

def compute_buy_price(base_price, broker_skill, buy_mod, sell_mod, price_roll):
    roll = price_roll + broker_skill + buy_mod - sell_mod

    if roll < 0: return base_price * 2
    if roll == 0: return base_price * 1.75
    if roll == 1: return base_price * 1.5
    if roll == 2: return base_price * 1.35
    if 2 < roll < 23:
        return base_price * (0.30 + (0.05 * (22 - roll)))
    return base_price * 0.25

def compute_sell_price(base_price, broker_skill, buy_mod, sell_mod, price_roll):
    roll = price_roll + broker_skill - buy_mod + sell_mod

    if roll < 0: return base_price * 0.3
    if roll == 0: return base_price * 0.4
    if roll < 11: return base_price * (0.4 + (0.05 * roll))
    if roll < 23: return base_price * (0.45 + (0.05 * roll))
    return base_price * 1.6

# --------------------------------------------------------------------------------------------
# TRADE INTERFACE
# --------------------------------------------------------------------------------------------

def get_available_goods():
    market = get_current_market()
    goods = []

    for name, data in market.items():

        price = compute_buy_price(
            data["base_price"],
            C()["broker_skill"],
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

def buy_good(name, tons):
    market = get_current_market()

    if name not in market:
        return "Not available."

    data = market[name]

    if tons <= 0 or tons > data["tons"]:
        return "Invalid quantity."

    if S()["cargo_used"] + tons > S()["cargo_capacity"]:
        return "No cargo space."

    price = compute_buy_price(
        data["base_price"],
        C()["broker_skill"],
        data["buy_mod"],
        data["sell_mod"],
        data["price_roll"]
    )

    cost = price * tons

    if S()["credits"] < cost:
        return "Insufficient credits."

    S()["credits"] -= cost
    reserve_cargo(name, tons, str(uuid.uuid4()))
    data["tons"] -= tons

    G().append({
        "name": name,
        "tons": tons,
        "unit_price": price,
        "week": STATE["current_week"]
    })

    return f"Bought {tons}t {name}"

def generate_cargo_manifest():
    system = hex_map[S()["position"]]
    sell_matrix = get_sell_matrix()

    manifest = []

    for item in G():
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

def sell_good(name, tons):
    matrix = get_sell_matrix()

    if name not in matrix:
        return "Cannot sell here."

    for item in G():
        if item["name"] == name:
            break
    else:
        return "No cargo."

    if tons <= 0 or tons > item["tons"]:
        return "Invalid amount."

    revenue = matrix[name]["unit_price"] * tons

    item["tons"] -= tons
    S()["credits"] += revenue

    # FIX: release proportional reservation safely
    for r in list(S().get("cargo_reservations", [])):
        if r.get("type") == name:
            remaining = r["tons"] - tons
            if remaining <= 0:
                S()["cargo_reservations"].remove(r)
            else:
                r["tons"] = remaining
            break

    if item["tons"] == 0:
        G().remove(item)

    return f"Sold {tons}t {name}"

# --------------------------------------------------------------------------------------------
# FREIGHT/MAIL
# --------------------------------------------------------------------------------------------

def generate_traffic_dm(system, current_week):
    cache = CACHE()["traffic_dm"]
    key = make_key(system["name"], current_week)

    if key in cache:
        return cache[key]

    uwp = system["uwp"]
    trade = system["trade_codes"]

    crew_effect = max(C()["broker_skill"], C()["streetwise_skill"])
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

    starport_effect = {
        "A": 2,
        "B": 1,
        "E": -1,
        "X": -3
    }.get(uwp[0], 0)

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

    cache[key] = dm
    return dm

def generate_cargo(system, current_week):
    cache = CACHE()["freight"]
    key = make_key(system["name"], current_week)

    if key in cache:
        return cache[key]

    dm = generate_traffic_dm(system, current_week)

    freight = {
        "incidental": generate_cargo_by_tier(system, current_week, dm, "incidental"),
        "minor": generate_cargo_by_tier(system, current_week, dm, "minor"),
        "major": generate_cargo_by_tier(system, current_week, dm, "major")
    }

    cache[key] = freight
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

    nearby = get_systems_within_range(S()["position"], 6)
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
    cache = CACHE()["mail"]
    key = make_key(system["name"], current_week)

    if key in cache:
        return cache[key]

    traffic_dm = generate_traffic_dm(system, current_week)
    mail_dm = compute_mail_dm(system, crew, ship, traffic_dm)

    nearby = get_systems_within_range(S()["position"], 6)
    if not nearby:
        result = {"available": False}
        cache[key] = result
        return result

    roll = roll_2d6() + mail_dm

    if roll >= 12:
        dest_coords, dest_system = r.choice(nearby)
        containers = roll_d6()

        result = {
            "available": True,
            "containers": containers,
            "tons": containers * 5,
            "pay_per_container": 25000,
            "total_pay": containers * 25000,
            "origin": system["name"],
            "destination": dest_system["name"],
            "destination_coords": dest_coords,
            "week": current_week
        }
    else:
        result = {"available": False}

    cache[key] = result
    return result

FREIGHT_RATES = {
    1: 1000,
    2: 1600,
    3: 3000,
    4: 7000,
    5: 7700,
    6: 86000
}

def accept_freight(lot):
    distance = hex_distance(S()["position"], lot["destination_coords"])

    if distance not in FREIGHT_RATES:
        return "Invalid route."

    tons = lot["tons"]

    if S()["cargo_used"] + tons > S()["cargo_capacity"]:
        return "Not enough cargo space."

    contract_id = str(uuid.uuid4())

    contract = {
        "contract_id": contract_id,
        "type": "freight",
        "origin": lot["origin"],
        "destination": lot["destination"],
        "destination_coords": lot["destination_coords"],
        "tons": tons,
        "rate": FREIGHT_RATES[distance],
        "accepted_week": STATE["current_week"],
        "base_value": tons * FREIGHT_RATES[distance],
        "status": "in_transit"
    }

    STATE["contracts"].append(contract)
    reserve_cargo("freight", tons, contract_id)

    return f"Accepted {tons}t freight to {lot['destination']}"

def deliver_freight():
    delivered = []

    for contract in STATE["contracts"]:
        if contract["type"] != "freight":
            continue

        if contract["destination_coords"] != S()["position"]:
            continue

        weeks_elapsed = STATE["current_week"] - contract["accepted_week"]

        value = compute_freight_value(contract, weeks_elapsed)

        S()["credits"] += value
        release_cargo(contract["contract_id"])

        contract["status"] = "delivered"
        contract["final_value"] = value

        delivered.append(contract)

    # remove delivered
    STATE["contracts"] = [c for c in STATE["contracts"] if c["status"] != "delivered"]

    return delivered

def compute_freight_value(contract, weeks_elapsed):
    base = contract["base_value"]

    if weeks_elapsed <= 4:
        return base

    extra_weeks = weeks_elapsed - 4

    value = base
    for _ in range(extra_weeks):
        value *= 0.75

    return int(value)

MAIL_RATE = 25000

def accept_mail(mail_offer):
    if not mail_offer.get("available"):
        return "No mail available."

    tons = mail_offer["tons"]

    if S()["cargo_used"] + tons > S()["cargo_capacity"]:
        return "Not enough cargo space."

    contract_id = str(uuid.uuid4())

    contract = {
        "contract_id": contract_id,
        "type": "mail",
        "origin": mail_offer["origin"],
        "destination": mail_offer["destination"],
        "destination_coords": mail_offer["destination_coords"],
        "tons": tons,
        "rate": MAIL_RATE,
        "accepted_week": STATE["current_week"],
        "base_value": tons * MAIL_RATE,
        "status": "in_transit"
    }

    STATE["contracts"].append(contract)
    reserve_cargo("mail", tons, contract_id)

    return f"Accepted {tons}t mail to {mail_offer['destination']}"

def deliver_mail():
    delivered = []

    for contract in STATE["contracts"]:
        if contract["type"] != "mail":
            continue

        if contract["destination_coords"] != S()["position"]:
            continue

        weeks_elapsed = STATE["current_week"] - contract["accepted_week"]

        value = compute_mail_value(contract, weeks_elapsed)

        S()["credits"] += value
        release_cargo(contract["contract_id"])

        contract["status"] = "delivered"
        contract["final_value"] = value

        delivered.append(contract)

    STATE["contracts"] = [c for c in STATE["contracts"] if c["status"] != "delivered"]

    return delivered

def compute_mail_value(contract, weeks_elapsed):
    base = contract["base_value"]

    if weeks_elapsed <= 2:
        return base

    extra = weeks_elapsed - 2
    value = base * (0.5 ** extra)

    return int(value)

# --------------------------------------------------------------------------------------------
# PASSENGERS
# --------------------------------------------------------------------------------------------

def generate_passenger_dm(system, current_week):
    cache = CACHE()["passenger_dm"]
    key = make_key(system["name"], current_week)

    if key in cache:
        return cache[key]

    uwp = system["uwp"]
    trade = system["trade_codes"]

    crew_effect = max(C()["broker_skill"], C()["streetwise_skill"])
    crew_effect += roll_2d6()
    crew_dm = 8 - crew_effect

    pop_digit = uwp[4]

    if pop_digit in ("1", "0"):
        pop_effect = -4
    elif pop_digit in ("6", "7"):
        pop_effect = 1
    elif pop_digit in ("8", "9", "A"):
        pop_effect = 3
    else:
        pop_effect = 0

    starport_effect = {
        "A": 2,
        "B": 1,
        "E": -1,
        "X": -3
    }.get(uwp[0], 0)

    zone_effect = 0
    if "Rz" in trade:
        zone_effect = -4
    elif "Az" in trade:
        zone_effect = 1

    dm = crew_dm + pop_effect + starport_effect + zone_effect

    cache[key] = dm
    return dm

def generate_passengers(system, current_week):
    cache = CACHE()["passengers"]
    key = make_key(system["name"], current_week)

    if key in cache:
        return cache[key]

    dm = generate_passenger_dm(system, current_week)

    freight = {
        "high": generate_passenger_by_tier(system, current_week, dm, "high"),
        "middle": generate_passenger_by_tier(system, current_week, dm, "middle"),
        "basic": generate_passenger_by_tier(system, current_week, dm, "basic"),
        "low": generate_passenger_by_tier(system, current_week, dm, "low")
    }

    cache[key] = freight
    return freight

passenger_tiers = {
    "low": {
        "dm_mod": 1,
        "label": "Low Passage"
    },
    "basic": {
        "dm_mod": 0,
        "label": "Basic Passage"
    },
    "middle": {
        "dm_mod": 0,
        "label": "Middle Passage"
    },
    "high": {
        "dm_mod": -4,
        "label": "High Passage"
    }
}

def compute_passenger_count(first_roll):
    if first_roll <= 1:
        return 0
    elif first_roll <= 3:
        return roll_d6()
    elif first_roll <= 6:
        return roll_2d6()
    elif first_roll <= 10:
        return roll_3d6()
    elif first_roll <= 13:
        return roll_d6() + roll_3d6()
    elif first_roll <= 15:
        return roll_2d6() + roll_3d6()
    elif first_roll == 16:
        return roll_3d6() + roll_3d6()
    elif first_roll == 17:
        return roll_d6() + roll_3d6() + roll_3d6()
    elif first_roll == 18:
        return roll_2d6() + roll_3d6() + roll_3d6()
    elif first_roll == 19:
        return roll_3d6() + roll_3d6() + roll_3d6()
    else:
        return roll_d6() + roll_3d6() + roll_3d6() + roll_3d6()
    
def generate_passenger_by_tier(system, current_week, dm, tier):

    config = passenger_tiers[tier]

    first_roll = roll_2d6() + dm + config["dm_mod"]
    count = compute_passenger_count(first_roll)

    nearby = get_systems_within_range(S()["position"], 6)
    if not nearby:
        return []

    passengers = []

    for i in range(count):
        dest_coords, dest_system = r.choice(nearby)

        passengers.append({
            "class": tier,
            "type": config["label"],
            "tier": tier,
            "origin": system["name"],
            "destination": dest_system["name"],
            "destination_coords": dest_coords,
            "week": current_week,
            "weeks_in_transit": 0
        })

    return passengers

PASSENGER_CLASSES = {
    "low": {
        "rates": {
            1: 700,
            2: 1300,
            3: 2200,
            4: 4300,
            5: 13000,
            6: 96000
        },
        "baggage_tonnage": 0.25,
        "berth_type": "low",
        "berths_used": 0.25
    },
    "basic": {
        "rates": {
            1: 2200,
            2: 2900,
            3: 4400,
            4: 8600,
            5: 9400,
            6: 93000
        },
        "baggage_tonnage": 0.25,
        "berth_type": "stateroom",
        "berths_used": 0.5
    },
    "middle": {
        "rates": {
            1: 6200,
            2: 9000,
            3: 15000,
            4: 31000,
            5: 34000,
            6: 350000
        },
        "baggage_tonnage": 0.5,
        "berth_type": "stateroom",
        "berths_used": 1
    },
    "high": {
        "rates": {
            1: 8500,
            2: 12000,
            3: 20000,
            4: 41000,
            5: 45000,
            6: 470000
        },
        "baggage_tonnage": 1,
        "berth_type": "stateroom",
        "berths_used": 2
    }
}

def available_staterooms():
    return S()["berths"] - S()["berths_used"]

def board_passenger(p):
    cls = PASSENGER_CLASSES[p["class"]]

    # STATEROOM PASSENGERS
    if cls["berth_type"] == "stateroom":
        required = cls["berths_used"]

        if S()["berths_used"] + required > S()["berths"]:
            return "No stateroom space."

        S()["berths_used"] += required
        p["storage"] = "stateroom"

    # LOW PASSENGERS CAN USE CARGO HOLD
    elif p["class"] == "low":
        group_size = p.get("group_size", 1)

        passengers_per_2tons = 4
        required_tons = int((group_size / passengers_per_2tons) * 2)

        if S()["cargo_used"] + required_tons > S()["cargo_capacity"]:
            return "No cargo space."

        contract_id = str(uuid.uuid4())
        reserve_cargo("passenger_low", required_tons, contract_id)
        p["contract_id"] = contract_id
        p["storage"] = "cargo_hold"
        p["cargo_tons_reserved"] = required_tons

    else:
        return "Cannot board without stateroom."

    STATE["passengers"].append(p)
    return "Boarded."

def disembark_passengers():
    arrived = []

    for p in STATE["passengers"]:
        if p["destination_coords"] != S()["position"]:
            continue

        cls = PASSENGER_CLASSES[p["class"]]

        distance = hex_distance(
            p.get("origin_coords", S()["position"]),
            p["destination_coords"]
        )
        rate = cls["rates"].get(distance, cls["rates"][6])

        payout = rate

        # release space
        if p.get("storage") == "stateroom":
            S()["berths_used"] -= cls["berths_used"]

        if p.get("storage") == "cargo_hold":
            release_cargo(p["contract_id"])

        # low passenger medical check
        if p["class"] == "low":
            medic = C().get("medic_skill", 0)
            tl = S().get("tech_level", 8)

            dm = medic + (1 if tl > 12 else 0)
            roll = roll_2d6() + dm

            if roll < 8:
                payout *= 0.5  # or complications hook

        S()["credits"] += payout
        arrived.append(p)

    STATE["passengers"] = [p for p in STATE["passengers"] if p not in arrived]

    return arrived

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

def recalc_ship_load():
    S()["berths_used"] = 0
    S()["cargo_used"] = 0

    for p in STATE["passengers"]:
        cls = PASSENGER_CLASSES[p["class"]]

        if p.get("storage") == "stateroom":
            S()["berths_used"] += cls["berths_used"]

        if p.get("storage") == "cargo_hold":
            S()["cargo_used"] += p["cargo_tons_reserved"]
