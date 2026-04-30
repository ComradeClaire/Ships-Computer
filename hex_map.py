import random as r

# --------------------------------------------------------------------------------------------
# TRADE CODES
# --------------------------------------------------------------------------------------------

# "Ag" Agricultural
# "As" Asteroid
# "Ba" Barren
# "De" Desert
# "Fl" Fluid Hydrographics
# "Ga" Garden
# "Hi" High Population
# "Ht" High Tech
# "Ic" Ice-Capped
# "In" Industrial
# "Lo" Low Population
# "Lt" Low Tech
# "Na" Non-Agricultiral
# "Ni" Non-Industrial
# "Po" Poor
# "Ri" Rich
# "Va" Vacuum
# "Wa" Water World
# "Az" Amber Zone
# "Rz" Red Zone
# "He" Hellworld

# "3I" Third Imperium
# "ImCs" Imperial Client State
# "SwCo" Sword Worlds Coalition
# "DaCf" Darrian Confederation
# "GfSk" Golden Fleet of the Star Khan
# "MnAc" Minerva Accord
# "Flor" Florian League
# 

# --------------------------------------------------------------------------------------------
# HEX MAP (placeholder)
# --------------------------------------------------------------------------------------------

hex_map = {
    (1, 2):{
        "name": "Junction",
        "uwp": "D550441-4",
        "trade_codes": ["De", "Ni", "Po", "Lt"],
        "tags": []
    },
    (1, 9):{
        "name": "Uniqua",
        "uwp": "D6225579-7",
        "trade_codes": ["Ni"],
        "tags": []
    },
    (1, 10):{
        "name": "Garoo",
        "uwp": "A200849-B",
        "trade_codes": ["Va", "Na", "Az"],
        "tags": []
    },
    (2, 3):{
        "name": "Stern-Stern",
        "uwp": "B421558-B",
        "trade_codes": ["Ni", "Po", "He", "DaCf"],
        "tags": ["G"]
    },
    (2, 10):{
        "name": "886-945",
        "uwp": "E833000-0",
        "trade_codes": ["Ba", "Po", "Lt"],
        "tags": ["G"]
    },
    (3, 1):{
        "name": "Nonym",
        "uwp": "C433898-A",
        "trade_codes": ["Na", "Po"],
        "tags": ["G", "A"]
    },
    (3, 5):{
        "name": "Laberv",
        "uwp": "B554443-7",
        "trade_codes": ["Ni", "DaCf"],
        "tags": ["G", "A"]
    },
    (3, 6):{
        "name": "Ektron",
        "uwp": "C432652-9",
        "trade_codes": ["Na", "Ni", "Po", "DaCf"],
        "tags": ["G"]
    },
    (4, 1):{
        "name": "Zamine",
        "uwp": "C897977-A",
        "trade_codes": ["Hi", "In", "DaCf"],
        "tags": ["G"]
    },
    (4, 5):{
        "name": "Engrange",
        "uwp": "C554769-8",
        "trade_codes": ["Ag", "DaCf"],
        "tags": ["G"]
    },
    (4, 6):{
        "name": "Ilium",
        "uwp": "B544831-9",
        "trade_codes": ["DaCf"],
        "tags": ["G", "N", "A"]
    },
    (4, 7):{
        "name": "Roget",
        "uwp": "B566777-9",
        "trade_codes": ["Ag", "Ri", "DaCf"],
        "tags": []
    },
    (4, 9):{
        "name": "Kardin",
        "uwp": "E553123-6",
        "trade_codes": ["Lo", "Po"],
        "tags": []
    },
    (4, 10):{
        "name": "Bularia",
        "uwp": "C774622-5",
        "trade_codes": ["Ag", "Ni", "Lt", "CsIm"],
        "tags": []
    },
    (5, 6):{
        "name": "Rorre",
        "uwp": "D765657-3",
        "trade_codes": ["Ag", "Ni", "Ga", "Ri", "Lt", "DaCf"],
        "tags": ["G"]
    },
    (5, 7):{
        "name": "Mire",
        "uwp": "A665A95-C",
        "trade_codes": ["Hi", "Ga", "Ht", "DaCf", "Cx"],
        "tags": ["N", "A"]
    },
    (5, 8):{
        "name": "Condaria",
        "uwp": "E54779B-5",
        "trade_codes": ["Ag", "Pi", "Lt", "Az"],
        "tags": ["G"]
    },
    (5, 10):{
        "name": "Dorannia",
        "uwp": "E42158A-8",
        "trade_codes": ["Ni", "Po", "He"],
        "tags": []
    },
    (6, 2):{
        "name": "Terant 340",
        "uwp": "D5405A7-9",
        "trade_codes": ["De", "Ni", "Po", "He", "DaCf"],
        "tags": ["G"]
    },
    (6, 4):{
        "name": "Jacent",
        "uwp": "A433744-D",
        "trade_codes": ["Na", "Po", "Ht", "DaCf"],
        "tags": []
    },
    (6, 5):{
        "name": "494-908",
        "uwp": "X893000-0",
        "trade_codes": ["Ba", "Lt", "Rz", "DaCf"],
        "tags": ["R"]
    },
    (6, 7):{
        "name": "Darrian",
        "uwp": "A463955-G",
        "trade_codes": ["Hi", "Ht", "DaCf"],
        "tags": ["G"]
    },
    (7, 1):{
        "name": "Torment",
        "uwp": "X433268-6",
        "trade_codes": ["Lo", "Po", "DaCf"],
        "tags": ["X"]
    },
    (7, 3):{
        "name": "Trifuge",
        "uwp": "C546556-9",
        "trade_codes": ["Ag", "Ni", "DaCf"],
        "tags": []
    },
    (7, 4):{
        "name": "Nosea",
        "uwp": "B4326BB-C",
        "trade_codes": ["Na", "Ni", "Po", "Ht", "Az", "DaCf"],
        "tags": []
    },
    (7, 7):{
        "name": "Spume",
        "uwp": "C540200-A",
        "trade_codes": ["De", "Lo", "Po", "He", "DaCf"],
        "tags": ["G"]
    },
    (7, 9):{
        "name": "Ator",
        "uwp": "D426258-7",
        "trade_codes": ["Lo"],
        "tags": ["G"]
    },
    (8, 2):{
        "name": "Cunnonic",
        "uwp": "E65767A-3",
        "trade_codes": ["Ag", "Ni", "Ga", "Lt", "DaCf"],
        "tags": ["G"]
    },
    (8, 10):{
        "name": "Debarre",
        "uwp": "B854123-9",
        "trade_codes": ["Lo", "CsIm"],
        "tags": ["G"]
    },
    (9, 1):{
        "name": "Hrunting",
        "uwp": "B563747-9",
        "trade_codes": ["Ri", "SwCo"],
        "tags": ["G", "N", "A"]
    },
    (9, 2):{
        "name": "Tizon",
        "uwp": "B586887-A",
        "trade_codes": ["Ri", "SwCo"],
        "tags": ["G", "N", "A"]
    },
    (9, 7):{
        "name": "Narsil",
        "uwp": "B574A55-A",
        "trade_codes": ["Hi", "In", "SwCo"],
        "tags": ["G", "N", "A"]
    },
    (9, 10):{
        "name": "Flammarion",
        "uwp": "A623514-B",
        "trade_codes": ["Ni", "Po", "3I"],
        "tags": ["N", "S"]
    },
    (10, 2):{
        "name": "Colada",
        "uwp": "B564685-B",
        "trade_codes": ["Ag", "Ni", "Ri", "SwCo"],
        "tags": ["G", "N", "A"]
    },
    (10, 6):{
        "name": "Anduril",
        "uwp": "B985855-B",
        "trade_codes": ["Ri", "SwCo"],
        "tags": ["G", "N", "A"]
    },
    (11, 1):{
        "name": "Mjolnir",
        "uwp": "B530544-A",
        "trade_codes": ["De", "Ni", "Po", "SwCo"],
        "tags": ["G", "N", "A"]
    },
    (11, 3):{
        "name": "Joyeuse",
        "uwp": "B564778-A",
        "trade_codes": ["Ag", "Ri", "Az" "SwCo"],
        "tags": ["G", "N", "A"]
    },
    (11, 6):{
        "name": "Orcrist",
        "uwp": "B8A6733-A",
        "trade_codes": ["Fl", "SwCo"],
        "tags": ["G", "N", "A"]
    },
    (11, 10):{
        "name": "Enos",
        "uwp": "E35059B-4",
        "trade_codes": ["De", "Ni", "Po", "Az", "SwCo"],
        "tags": ["A"]
    },
    (12, 1):{
        "name": "Gungnir",
        "uwp": "B544779-8",
        "trade_codes": ["Ag"],
        "tags": ["G", "A"]
    },
    (12, 3):{
        "name": "Gram",
        "uwp": "A895957-C",
        "trade_codes": ["Hi", "In", "Ht", "SwCo", "Cx"],
        "tags": ["G", "N", "A"]
    },
    (12, 5):{
        "name": "Excalibur",
        "uwp": "B424755-A",
        "trade_codes": ["SwCo"],
        "tags": ["G", "N", "A"]
    },
    (13, 4):{
        "name": "Tyrfing",
        "uwp": "B637735-A",
        "trade_codes": ["SwCo"],
        "tags": ["G", "N", "A"]
    },
    (13, 5):{
        "name": "Sacnoth",
        "uwp": "A775956-C",
        "trade_codes": ["Hi", "In", "Ht", "SwCo"],
        "tags": ["G", "N", "A"]
    },
    (13, 9):{
        "name": "Caladbolg",
        "uwp": "B565776-A",
        "trade_codes": ["Ag", "Ri", "3I"],
        "tags": ["S"]
    },
    (14, 4):{
        "name": "Beater",
        "uwp": "B685686-A",
        "trade_codes": ["Ag", "Ni", "Ga", "Ri", "SwCo"],
        "tags": ["N", "A"]
    },
    (14, 9):{
        "name": "Gunn",
        "uwp": "E544110-8",
        "trade_codes": ["Lo", "Az", "3I"],
        "tags": ["G"]
    },
    (14, 10):{
        "name": "Caliburn",
        "uwp": "E000514-A",
        "trade_codes": ["As", "Ni", "Va", "3I"],
        "tags": ["G"]
    },
    (15, 2):{
        "name": "Drynwyn",
        "uwp": "B958812-A",
        "trade_codes": ["SwCf"],
        "tags": ["G", "N", "A"]
    },
    (15, 3):{
        "name": "Durendal",
        "uwp": "B687734-B",
        "trade_codes": ["Ag", "Ga", "Ri", "SwCo"],
        "tags": ["G", "N", "A"]
    },
    (15, 4):{
        "name": "Hofud",
        "uwp": "B666853-A",
        "trade_codes": ["Ga", "Ri", "SwCo"],
        "tags": ["G", "N", "A"]
    },
    (15, 5):{
        "name": "Sting",
        "uwp": "B645796-A",
        "trade_codes": ["Ag", "SwCo"],
        "tags": ["G", "N", "A"]
    },
    (15, 6):{
        "name": "Biter",
        "uwp": "B354623-A",
        "trade_codes": ["Ag", "Ni", "SwCo"],
        "tags": ["G", "N", "A"]
    },
    (15, 9):{
        "name": "Steel",
        "uwp": "E655000-0",
        "trade_codes": ["Ba", "Ga", "Lt", "SwCo"],
        "tags": ["G", "R"]
    },
    (16, 6):{
        "name": "Iron",
        "uwp": "E529000-0",
        "trade_codes": ["Ba", "Lt", "SwCo"],
        "tags": ["G", "R"]
    },
    (16, 7):{
        "name": "Bronze",
        "uwp": "E201000-0",
        "trade_codes": ["Ba", "Ic", "Va", "Lt", "SwCo"],
        "tags": ["R"]
    },
    (16, 8):{
        "name": "Mithril",
        "uwp": "E568000-0",
        "trade_codes": ["Ba", "Lt", "SwCo"],
        "tags": ["G", "R"]
    },
    (17, 1):{
        "name": "Arba",
        "uwp": "C200200-C",
        "trade_codes": ["Lo", "Ht", "Va", "3I"],
        "tags": []
    },
    (17, 7):{
        "name": "Wardn",
        "uwp": "B756486-B",
        "trade_codes": ["Ni", "Ga", "3I"],
        "tags": ["G", "S"]
    },
    (17, 8):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
        "tags": []
    },
    (17, 9):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
        "tags": []
    },
    (18, 2):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
        "tags": []
    },
    (18, 4):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
        "tags": []
    },
    (18, 5):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
        "tags": []
    },
    (18, 6):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
        "tags": []
    },
    (19, 4):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
        "tags": []
    },
    (19, 7):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
        "tags": []
    },
    (19, 10):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (20, 4):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (21, 4):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (21, 5):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (21, 8):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (21, 9):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (22, 4):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (23, 1):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (23, 2):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (23, 3):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (23, 4):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (23, 5):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (23, 7):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (24, 5):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (24, 6):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (24, 10):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (25, 1):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (26, 2):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (26, 9):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (27, 4):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (27, 8):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (27, 9):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (28, 1):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (28, 4):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (28, 5):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (28, 7):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (29, 2):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (29, 4):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (29, 9):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (29, 10):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (30, 3):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (31, 5):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (31, 7):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (1, 14):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (1, 20):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (2, 14):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (2, 17):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (3, 12):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (3, 13):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (3, 20):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (4, 12):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (4, 14):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (4, 17):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (5, 13):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (5, 20):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (6, 15):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (6, 16):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (6, 17):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (6, 19):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (6, 20):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (7, 14):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (7, 15):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (7, 17):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (7, 20):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (8, 12):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (8, 14):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (8, 15):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (8, 20):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (10, 12):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (10, 14):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (10, 16):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (10, 19):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (11, 12):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (11, 14):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (11, 18):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (12, 12):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (12, 16):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (12, 18):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (12, 19):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (13, 14):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (13, 15):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (13, 19):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (13, 20):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (14, 15):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (15, 13):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (15, 14):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (15, 17):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (15, 18):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (15, 20):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (16, 16):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (16, 17):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (17, 17):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (17, 20):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (18, 12):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (18, 15):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (18, 17):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (19, 14):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (19, 15):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (19, 16):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (19, 19):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (20, 12):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (20, 16):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (20, 18):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (21, 11):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (21, 17):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (21, 19):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (22, 11):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (22, 13):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (22, 15):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (22, 18):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (22, 19):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (22, 20):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (23, 14):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (23, 15):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (23, 19):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (24, 13):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (24, 19):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (25, 14):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (25, 15):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (25, 19):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (26, 12):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (26, 16):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (26, 18):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (27, 11):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (27, 19):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (28, 15):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (28, 18):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (28, 19):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (28, 20):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (29, 13):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (29, 15):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (29, 16):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (29, 20):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (30, 11):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (30, 13):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (30, 16):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (30, 19):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (31, 14):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (32, 11):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (32, 16):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (32, 17):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (1, 30):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (2, 21):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (2, 23):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (3, 25):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (3, 27):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (3, 28):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (4, 22):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (4, 27):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (4, 29):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (5, 22):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (5, 24):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (6, 21):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
    },
    (6, 24):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
        "tags": []
    },
    (7, 22):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
        "tags": []
    },
    (7, 23):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
        "tags": []
    },
    (7, 24):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
        "tags": []
    },
    (7, 25):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
        "tags": []
    },
    (7, 28):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
        "tags": []
    },
    (8, 25):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
        "tags": []
    },
    (9, 21):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
        "tags": []
    },
    (9, 23):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
        "tags": []
    },
    (9, 25):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
        "tags": []
    },
    (9, 29):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
        "tags": []
    },
    (9, 30):{
        "name": ,
        "uwp": ,
        "trade_codes": ,
        "tags": []
    },
}