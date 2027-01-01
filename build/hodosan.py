# -*- coding: utf-8 -*-
# Sat Jan 2 2027: Hodosan (宝登山) hike in Nagatoro, picked Jan 1 in place of Nokogiriyama (done before).
# Trains read for Jan 2 on Yahoo! Transit on Jan 1. Trail: YAMAP magazine course 2. Zoo and ropeway fares:
# YAMA HACK article on SUSABINO ZOOMEE, read Jan 1. Photos from Wikimedia Commons, licences read Jan 1.
import urllib.parse
from data import IMG
import stops
from stops import PH, FOOD, PLACE, _entry
from rides import LINES, RIDES, POINTS, SLUGS, ride
from book import BOOK

S = "hodosan"
LINES.setdefault("TJ", ("sq", "#004098", "TJ", "Tobu Tojo Line"))
LINES.setdefault("JS", ("sq", "#e21f26", "JS", "JR Shonan-Shinjuku Line"))
LINES.setdefault("CR", ("sq", "#e58a00", "CR", "Chichibu Railway"))

stops.LIC.update({
    "Chimonanthus_praecox_at_Mount_Hodo.jpg": ("Kirin7739", "CC BY 4.0", 1985),
    "Trail_of_Mount_Hodo_3.png": ("Tmv", "CC BY-SA 4.0", 4032),
    "Trail_of_Mount_Hodo_6.png": ("Tmv", "CC BY-SA 4.0", 4032),
    "Trail_of_Mount_Hodo_10.png": ("Tmv", "CC BY-SA 4.0", 3024),
    "Chichibu,Nagatoro,Saitama_-_Hodo-san_宝登山三角点_(1804297567).jpg": ("Yamaguchi Yoshiaki", "CC BY-SA 2.0", 853),
    "Hodosan_top.jpg": ("清兵衛", "CC BY-SA 3.0", 640),
    "Head_Shrine_of_Hodosan_Shrine_in_Nagatoro,_Saitama_1.png": ("Tmv", "CC BY-SA 4.0", 3024),
    "Hodo-sancho-sta.JPG": ("D700master", "CC BY 3.0", 4256),
    "Hodosan-Ropeway-Banbi.JPG": ("D700master", "CC BY 3.0", 4256),
    "Hodo-Sanroku_Station_01.jpg": ("Suikotei", "CC BY-SA 4.0", 4320),
    "Hodosan_Shrine_(Mt._Treasure-climb_Shrine)_-_宝登山神社_-_panoramio_(13).jpg": ("Carbonium", "CC BY 3.0", 2464),
})
PH.update({k: _entry(f, c) for k, (f, c) in {
    "hd_robai": ("Chimonanthus_praecox_at_Mount_Hodo.jpg", "Wintersweet (robai) in flower on Mt Hodo"),
    "hd_trail3": ("Trail_of_Mount_Hodo_3.png", "The trail up Mt Hodo"),
    "hd_trail6": ("Trail_of_Mount_Hodo_6.png", "The trail up Mt Hodo, further along"),
    "hd_trail10": ("Trail_of_Mount_Hodo_10.png", "Steps on the trail up Mt Hodo"),
    "hd_trig": ("Chichibu,Nagatoro,Saitama_-_Hodo-san_宝登山三角点_(1804297567).jpg", "The survey marker at the top of Mt Hodo"),
    "hd_top": ("Hodosan_top.jpg", "The top of Mt Hodo"),
    "hd_okumiya": ("Head_Shrine_of_Hodosan_Shrine_in_Nagatoro,_Saitama_1.png", "Okumiya, the shrine at the top"),
    "hd_rwtop": ("Hodo-sancho-sta.JPG", "The ropeway's top station"),
    "hd_rw": ("Hodosan-Ropeway-Banbi.JPG", "One of the Hodosan Ropeway cars"),
    "hd_rwbase": ("Hodo-Sanroku_Station_01.jpg", "The ropeway's bottom station"),
    "hd_shrine": ("Hodosan_Shrine_(Mt._Treasure-climb_Shrine)_-_宝登山神社_-_panoramio_(13).jpg", "Hodosan Shrine at the foot of the mountain"),
}.items()})
PLACE.update({"hd_rwtop", "hd_okumiya", "hd_robai", "hd_top", "hd_trig"})

Q = lambda s: urllib.parse.quote(s)


def walk(a, b):
    return f"https://www.google.com/maps/dir/?api=1&origin={Q(a)}&destination={Q(b)}&travelmode=walking"


def search(q):
    return f"https://www.google.com/maps/search/?api=1&query={Q(q)}"


NOG, TOP, BASE, NAG = "野上駅", "宝登山山頂", "宝登山ロープウェイ 山麓駅", "長瀞駅"

STEPS = [
    ("07:00", "Myogadani 7:00 → Nogami 9:19", "茗荷谷→池袋→小川町→寄居→野上", "", NOG, "go"),
    ("09:20", "Nogami station 9:20 → trailhead 9:35", "野上駅→長瀞アルプス登山口", "", walk(NOG, "長瀞アルプス 登山口"), "go"),
    ("09:35", "The Nagatoro Alps ridge trail", "長瀞アルプス", "", search("長瀞アルプス"), "see"),
    ("11:00", "The last climb: about 200 wooden steps", "宝登山 北登山口", "", search("宝登山"), "see"),
    ("11:30", "An hour at the top: lunch, the shrine and the view", "宝登山山頂・奥宮・ロウバイ園", "", search(TOP), "eat"),
    ("12:15", "Plan A, the main one: walk down to Nagatoro", "宝登山→宝登山神社→長瀞駅", "", walk(TOP, NAG), "go"),
    ("12:20", "Plan B: ropeway down, then walk to the station", "宝登山ロープウェイ→長瀞駅", "", walk(BASE, NAG), "go"),
    ("12:58", "Plan B: Nagatoro 12:58 → Myogadani 15:02", "長瀞→熊谷→池袋→茗荷谷", "", "茗荷谷駅", "go"),
    ("13:10", "Plan A: Hodosan Shrine on the way down", "宝登山神社", "", search("宝登山神社"), "see"),
    ("13:47", "Plan A: Nagatoro 13:47 → Myogadani 16:02", "長瀞→熊谷→池袋→茗荷谷", "", "茗荷谷駅", "go"),
]
L = {"07:00": ("train", "2h19, three changes", "¥1,590"),
     "09:20": ("walk", "about 10 to 15 min", "Free"),
     "12:15": ("walk", "about 1h15 with the shrine (estimate)", "Free"),
     "12:20": ("cable", "5 min, then about 20 min on foot", "¥700"),
     "12:58": ("train", "2h04, two changes", "¥2,062"),
     "13:47": ("train", "2h15, two changes", "¥2,062")}

MYO, IKE, TIKE, OGA = ("Myogadani", "茗荷谷"), ("Ikebukuro", "池袋"), ("Tobu Ikebukuro", "東武池袋"), ("Ogawamachi", "小川町")
YOR, NOGA, NAGA = ("Yorii", "寄居"), ("Nogami", "野上"), ("Nagatoro", "長瀞")
KUM = ("Kumagaya", "熊谷")

RIDE = {
    "07:00": [
        ride("M", "7:00", MYO, IKE, "7:04", ("Ikebukuro-bound", "池袋行"), "Platform 2", "23", "Ride at the front. It gets in at platform 1."),
        ride("TJ", "7:10", TIKE, OGA, "8:22", ("Ogawamachi-bound", "小川町行"), "Platform 2", "01",
             "It starts at Ikebukuro, so you should get a seat. No seat fee.", name="Tobu Tojo Line, express 急行"),
        ride("TJ", "8:29", OGA, YOR, "8:46", ("Yorii-bound", "寄居行"), "Platform: check the board", "",
             "It starts at Ogawamachi. It gets in at platform 1 or 2.", name="Tobu Tojo Line, local"),
        ride("CR", "9:03", YOR, NOGA, "9:19", ("Kagemori-bound", "影森行"), "Platform 3 or 4: check the board", "",
             "It gets in at platform 2."),
    ],
    "12:58": [
        ride("CR", "12:58", NAGA, KUM, "13:49", ("Kumagaya-bound", "熊谷行"), "Platform 1", "", "It gets in at platform 5 or 6. 7 minutes to change to JR."),
        ride("JS", "13:56", KUM, IKE, "14:52", ("Odawara-bound", "小田原行"), "Platform 1 or 2: check the board", "",
             "Special rapid. It gets in at platform 2.", name="JR Shonan-Shinjuku Line, special rapid 特別快速"),
        ride("M", "14:57", IKE, MYO, "15:02", ("Honancho-bound", "方南町行"), "Platform 1", "25", "It starts at Ikebukuro."),
    ],
    "13:47": [
        ride("CR", "13:47", NAGA, KUM, "14:38", ("Kumagaya-bound", "熊谷行"), "Platform 1", "", "Ride at the back. It gets in at platform 5 or 6, with 18 minutes to change to JR."),
        ride("JS", "14:56", KUM, IKE, "15:53", ("Odawara-bound", "小田原行"), "Platform 1 or 2: check the board", "",
             "Special rapid. It gets in at platform 2.", name="JR Shonan-Shinjuku Line, special rapid 特別快速"),
        ride("M", "15:57", IKE, MYO, "16:02", ("Honancho-bound", "方南町行"), "Platform 2", "25", "It starts at Ikebukuro."),
    ],
}
PTS = {
    "07:00": ["Tap in with Suica or PASMO. I couldn't confirm that the Chichibu Railway gates take them, so keep some cash for a ticket.",
              "There's no time for a stop on the way, so eat breakfast before you leave and bring water and a snack.",
              "The last toilets before the trail are at the trailhead."],
    "09:20": ["Along the road northwest from the station to the trailhead junction.", "Use the toilet there. There are none on the trail."],
    "09:35": [("Trail", "5.2 km with about 474 m of climbing, a little less than Nokogiriyama's steps. No technical parts, but the start is a steady climb, so take it slowly."),
              ("Way", "Up and down along the ridge, following the signs for 宝登山 (Hodosan). An asphalt forest road near the end means you're close."),
              ("Small fee", "One stretch crosses private land, where ¥100 was asked as of January 2025. Keep coins handy."),
              ("Ice", "It may be -5°C at dawn. I couldn't confirm that the trail is free of ice, so wear shoes with grip.")],
    "11:00": ["About 200 wooden steps from the north trailhead, the hardest part of the day.",
              "A short rocky bit near the top can be passed on the right."],
    "11:30": [("Eat", "SUSABINO KITCHEN by the top station lists an onigiri set at ¥900, from 11:00 until sold out. I couldn't confirm it myself, so bring a snack too."),
              ("See", "Okumiya, the small shrine at the top, and views over the Chichibu hills."),
              ("Flowers", "The wintersweet garden has about 3,000 trees and is usually at its best from late December to late February. I couldn't confirm whether it's in flower yet."),
              ("Sit", "There are few benches, and stoves aren't allowed. The top station has toilets and vending machines."),
              ("Leave by", "12:15, so you get an hour at most.")],
    "12:15": [("Way", "Down the forest road on the east side, past Hodosan Shrine, to Nagatoro station. Free."),
              ("Time", "About 1 hour to the shrine and 20 minutes more to the station. These are my estimates, so check the signs at the top."),
              ("Train", "The 13:47 from Nagatoro gets you home at 16:02. If you're late, the 14:14 gets you home at 16:34.")],
    "12:20": [("Fare", "¥700 one way, about 5 minutes."),
              ("Hours", "I couldn't confirm the times for Jan 2. It usually runs often through the day."),
              ("Then", "About 20 minutes on foot to Nagatoro station, past Hodosan Shrine. The free shuttle bus only starts on Jan 16.")],
    "12:58": ["Home at 15:02, an hour earlier than Plan A."],
    "13:10": ["A well-known New Year shrine at the foot of the mountain, free. Expect visitors on Jan 2.",
              "About 20 minutes from here to Nagatoro station. Be there by 13:40."],
    "13:47": ["Miss it and the 14:14 from Nagatoro gets you home at 16:34, the same way."],
}
SHOTS = {
    "09:35": ["hd_trail3", "hd_trail6"],
    "11:00": ["hd_trail10"],
    "11:30": ["hd_okumiya", "hd_robai", "hd_top", "hd_trig", "hd_rwtop"],
    "12:20": ["hd_rw", "hd_rwbase"],
    "13:10": ["hd_shrine"],
}


def apply(trips, stop_map, legs):
    for d in (RIDES, POINTS, legs):
        for k in [k for k in d if k[0] == S]:
            del d[k]
    SLUGS.add(S)
    RIDES.update({(S, k): v for k, v in RIDE.items()})
    POINTS.update({(S, k): v for k, v in PTS.items()})
    legs.update({(S, k): v for k, v in L.items()})
    for key, f, cap in (("hd_hero", "Chimonanthus_praecox_at_Mount_Hodo.jpg", "Wintersweet in flower on Mt Hodo"),
                        ("hd_big_shrine", "Hodosan_Shrine_(Mt._Treasure-climb_Shrine)_-_宝登山神社_-_panoramio_(13).jpg", "Hodosan Shrine at the foot of the mountain"),
                        ("hd_big_rw", "Hodosan-Ropeway-Banbi.JPG", "The Hodosan Ropeway")):
        big = _entry(f, cap)
        big["src"] = big["src"].replace("/500px-", "/960px-")
        IMG[key] = big
    stop_map[S] = {k: v[0] for k, v in SHOTS.items()}
    FOOD[S] = ["onigiri"]
    BOOK[S] = [("Nothing to book", "none",
                "Trains and the ropeway are paid on the day. Keep some coins for the ¥100 trail fee and cash in case a gate doesn't take your card.")]
    trips[:] = [t for t in trips if t["slug"] != S]
    trips.append(dict(
        slug=S, order=6.2, name="Hodosan", ja="宝登山", date="Sat Jan 2", backup="None", kind="Hike",
        tagline="A gentle ridge walk to a winter flower garden and a small shrine on top, an hour there, then down on foot or by ropeway.",
        hero="hd_hero", gallery=["hd_big_shrine", "hd_big_rw"], shots=SHOTS, timeline=STEPS,
        highlights=["Nagatoro Alps ridge walk", "Wintersweet garden on top", "Walk down past Hodosan Shrine"],
        budget="about ¥4,650 walking down, ¥5,350 by ropeway", leave="7:00 from Myogadani", home="16:02 walking down, 15:02 by ropeway",
        checked="Jan 1, 2027",
        foot_note="Trains, the trail and fares were checked on Jan 1, 2027, for Sat Jan 2. The ropeway's Jan 2 times, the walking time down, ice on the trail and the lunch spot aren't confirmed.",
        plan_note="Trains are for Sat Jan 2, read on Yahoo! Transit on Jan 1. Walking times are estimates.",
        why_title="How the day works",
        why=("Four easy trains, with the two long ones starting where you board, so you sit. "
             "About two hours of ridge walking, no harder than Nokogiriyama, gets you to the top by about 11:30. "
             "You take an hour there for lunch and the view, then walk down past Hodosan Shrine and are home at 16:02. "
             "Tired? The ropeway down gets you home at 15:02."),
        events=[
            "Hodosan Shrine at the foot is a well-known New Year shrine, so expect visitors on Jan 2.",
            "The wintersweet garden is usually at its best from late December to late February.",
        ],
        plans=[dict(title="If you want to change the day", steps=[
            ("", "Plan B, ropeway down", "Ride down at about 12:20 for ¥700, walk 20 minutes to the station and take the 12:58. Home at 15:02."),
            ("", "Late off the top", "Walking down, the 14:14 from Nagatoro still gets you home at 16:34."),
            ("", "Icy trail", "Turn back to Nogami and take the ropeway up from Nagatoro instead."),
        ])],
        budget_lines=[
            ("Trains there", "¥1,590"),
            ("Trains home", "¥2,062"),
            ("Lunch (listed onigiri set)", "about ¥900"),
            ("Private trail stretch", "¥100"),
            ("Ropeway down, only for Plan B", "¥700"),
        ],
        sights=[
            ("Nagatoro Alps trail", "Daylight", "¥100 for a private stretch"),
            ("Hodosan Ropeway (Plan B)", "Jan 2 times not confirmed", "¥700 one way"),
            ("Hodosan Shrine and Okumiya", "Daytime", "Free"),
        ],
        food=[
            ("SUSABINO KITCHEN", "SUSABINO KITCHEN", "By the ropeway's top station, near the summit",
             "Listed onigiri set at ¥900. I couldn't confirm it, so bring a snack too.", "Listed from 11:00 until sold out", search("宝登山山頂駅")),
        ],
        watch=[
            "It may be -5°C at dawn, so the trail could be icy in shaded parts. Wear shoes with grip.",
            "The trail has no toilets. Use the ones at the trailhead and the top station.",
            "The walking time down is my estimate. Leave the top by 12:15 for the 13:47.",
            "The ropeway's Jan 2 times aren't confirmed.",
        ],
        weather="Forecast for Nagatoro read Jan 1 at 17:00: sunny, -5 to 9°C, wind up to 3 m/s. Very cold early, so wear warm layers you can take off on the climb, plus gloves and a hat.",
    ))
