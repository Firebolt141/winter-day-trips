# -*- coding: utf-8 -*-
# Sun Jan 3 2027: Kawagoe is back on (user, Jan 2 17:48). Two plans after the Kitain market, picked there by 10:35.
# Plan A: old town with a curry lunch (no soba, their Dec 27 ask). Plan B: Saitama Children's Zoo.
# Zoo plan and its caveats from the "fun things" thread's Jan 2 report; trains read for Jan 3 on Yahoo! Transit on Jan 2.
import urllib.parse
import stops
from stops import PH, FOOD, PLACE, _entry
from rides import LINES, RIDES, POINTS, SLUGS, ride
from book import BOOK

S = "kawagoe"
LINES.setdefault("TJ", ("sq", "#004098", "TJ", "Tobu Tojo Line"))

stops.LIC.update({
    "Capybaras_in_Saitama_Children's_Zoo.JPG": ("Doricono", "CC BY-SA 3.0", 2544),
    "Kodomo-shizen-zoo.jpg": ("Miyarin", "CC BY-SA 3.0", 640),
    "SCzoo_Children's_Castle.jpg": ("Minkuru3296", "CC BY-SA 4.0", 2992),
    "SCzoo_Koala.jpg": ("Minkuru3296", "CC BY-SA 4.0", 2696),
    "Quokka_Selfie.jpg": ("Simon_sees", "CC BY 2.0", 1280),
})
PH.update({k: _entry(f, c) for k, (f, c) in {
    "kz_capy": ("Capybaras_in_Saitama_Children's_Zoo.JPG", "Capybaras at Saitama Children's Zoo"),
    "kz_gate": ("Kodomo-shizen-zoo.jpg", "Saitama Children's Zoo, where the restaurant is"),
    "kz_castle": ("SCzoo_Children's_Castle.jpg", "Children's Castle at Saitama Children's Zoo"),
    "kz_koala": ("SCzoo_Koala.jpg", "A koala at Saitama Children's Zoo"),
    "kz_quokka": ("Quokka_Selfie.jpg", "A quokka (this one in Australia)"),
}.items()})

PLACE.add("kz_gate")

Q = lambda s: urllib.parse.quote(s)
walk = lambda a, b: f"https://www.google.com/maps/dir/?api=1&origin={Q(a)}&destination={Q(b)}&travelmode=walking"
ZOO, CURRY = "埼玉県こども動物自然公園", "COEDO TRADISH CURRY Jam3281"

NEW = [
    ("10:35", "Plan B: walk to Kawagoe station", "喜多院→川越駅", "", walk("喜多院", "川越駅"), "go"),
    ("11:06", "Plan B: Kawagoe 11:06 → Takasaka 11:25", "川越→高坂", "", "高坂駅", "go"),
    ("11:25", "Plan B: bus or walk to the zoo", "高坂駅→埼玉県こども動物自然公園", "", walk("高坂駅", ZOO), "go"),
    ("11:30", "Plan A: curry lunch", CURRY, "", CURRY, "eat"),
    ("12:00", "Plan B: quokkas, then the zoo", "埼玉県こども動物自然公園 クオッカ", "", ZOO, "see"),
    ("12:30", "Plan A: storehouse street and Toki no Kane", "蔵造りの町並み・時の鐘", "", "川越一番街", "see"),
    ("13:00", "Plan B: lunch at Restaurant Gazebo", "レストラン ガゼボ", "", ZOO + " ガゼボ", "eat"),
    ("13:15", "Plan A: Kashiya Yokocho candy alley", "菓子屋横丁", "", "菓子屋横丁", "eat"),
    ("14:00", "Plan B: capybara hot bath", "カピバラ温泉", "", ZOO + " カピバラ", "see"),
    ("14:15", "Plan A: Kawagoe Hikawa Shrine", "川越氷川神社", "", "川越氷川神社", "see"),
    ("15:07", "Plan B: Takasaka 15:07 → Myogadani 16:14", "高坂→池袋→茗荷谷", "", "高坂駅", "go"),
    ("15:15", "Plan A: coffee break", "ミナミマチコーヒー", "", "ミナミマチコーヒー", "eat"),
]
RENAME = {"16:08": "Plan A: walk to Kawagoe-shi, then home"}

KAW, TAKA, TIKE, IKE, MYO = ("Kawagoe", "川越"), ("Takasaka", "高坂"), ("Tobu Ikebukuro", "東武池袋"), ("Ikebukuro", "池袋"), ("Myogadani", "茗荷谷")
RIDE = {
    "11:06": [ride("TJ", "11:06", KAW, TAKA, "11:25", ("Shinrinkoen-bound", "森林公園行"), "Platform 2", "", "It gets in at platform 1.")],
    "15:07": [
        ride("TJ", "15:07", TAKA, TIKE, "16:02", ("Ikebukuro-bound", "池袋行"), "Platform 2", "",
             "Ride in the middle of the train.", name="Tobu Tojo Line, express 急行"),
        ride("M", "16:09", IKE, MYO, "16:14", ("Honancho-bound", "方南町行"), "Platform 2", "25", "It starts at Ikebukuro. It gets in at platform 1."),
    ],
}
PTS = {
    "09:00": ["Browse the daruma stalls before the crowds build. Fire rites every 30 min.",
              "Inside: halls moved from Edo Castle and the 500+ stone Rakan statues (paid, fee not found).",
              ("Pick a plan", "Decide here by 10:35. Plan A stays in the old town, home 16:58. Plan B goes to the zoo, home 16:14.")],
    "10:35": ["About 25 minutes on foot, by my estimate.", "Tobu's extra buses from Kitain-mae also go to Kawagoe station."],
    "11:06": ["No seat fee."],
    "11:25": ["A bus from the west exit takes about 5 minutes. I couldn't find its Jan 3 times.",
              "On foot it's about 30 minutes."],
    "11:30": [("Way", "About 15 minutes on foot from Kitain, by my estimate."),
              ("Eat", "Curry, in place of the soba. Listed as open 11:00 to 16:00 on Jan 3.")],
    "12:00": [("Quokkas", "Outdoors until 1 PM, so see them first."),
              ("Entry", "¥900.")],
    "12:30": ["Ichibangai's black-plastered Edo-era shops, about 10 minutes on foot.",
              "Toki no Kane, Kawagoe's bell tower, usually rings at 12:00, 15:00 and 18:00."],
    "13:00": ["Inside the zoo. I couldn't confirm its New Year hours, so bring a snack just in case."],
    "13:15": ["Old-style sweets. Sweet potato chips ¥600 at Koedo Osatsuan, candied sweet potato ¥550 at Iwata."],
    "14:00": ["The capybaras soak in a hot bath in winter.",
              "On a warm day they may skip it. Sunday's forecast is sunny, up to about 9°C."],
    "14:15": ["A matchmaking shrine with New Year crowds. Free."],
    "15:07": ["Leave the zoo by about 14:35 to walk back, or catch the bus.",
              "Tap in with Suica or PASMO. No seat fee."],
    "15:15": ["Crème brûlée ¥480. Open 9:00 to 19:00."],
}
L = {"10:35": ("walk", "about 25 min (estimate)", "Free"),
     "11:06": ("train", "19 min", "¥324"),
     "11:25": ("bus", "about 5 min, or 30 min on foot", ""),
     "15:07": ("train", "1h07, one change", "¥848")}
SHOTS = {
    "09:00": ["daruma"],
    "11:25": ["kz_gate"],
    "11:30": ["curryrice"],
    "12:00": ["kz_quokka", "kz_koala"],
    "12:30": ["ichibangai", "kawagoe_toki"],
    "13:00": ["kz_castle"],
    "13:15": ["kashiya"],
    "14:00": ["kz_capy"],
    "14:15": ["hikawa"],
    "15:15": ["coffee"],
}


def apply(trips, stop_map, legs):
    t = next(t for t in trips if t["slug"] == S)
    keep = [x for x in t["timeline"] if x[0] in ("07:48", "08:40", "09:00", "16:08")]
    keep = [(x[0], RENAME.get(x[0], x[1]), *x[2:]) for x in keep]
    t["timeline"] = sorted(keep + NEW, key=lambda x: x[0])
    SLUGS.add(S)
    for k, v in RIDE.items():
        RIDES[(S, k)] = v
    for k, v in PTS.items():
        POINTS[(S, k)] = v
    legs.update({(S, k): v for k, v in L.items()})
    stop_map[S] = {k: v[0] for k, v in SHOTS.items()}
    t["shots"] = SHOTS
    old = {f[0]: (f, p) for f, p in zip(t["food"], FOOD[S])}
    food = [
        (("COEDO TRADISH CURRY Jam3281", CURRY, "Old town, near Ichibangai", "Plan A lunch. Warm curry, in place of the soba.",
          "Listed 11:00 to 16:00 on Jan 3", CURRY), "curryrice"),
        (("Restaurant Gazebo", "レストラン ガゼボ", "Inside Saitama Children's Zoo", "Plan B lunch.",
          "New Year hours not confirmed", ZOO + " ガゼボ"), "kz_gate"),
    ] + [old[n] for n in ("Makotoya, main shop", "Daikoku, Kashiya Yokocho shop", "Koedo Osatsuan", "Minamimachi Coffee", "Daigakuimo Kawagoe Iwata") if n in old]
    t["food"] = [f for f, _ in food]
    FOOD[S] = [p for _, p in food]
    BOOK[S] = [("Nothing to book", "none",
                "Trains, the Kitain market and the zoo are paid on the day. Restaurants are walk-in, so expect queues on Jan 3.")]
    t.update(
        tagline="Kitain's once-a-year daruma market, then the old town with a curry lunch, or quokkas and capybaras at Saitama Children's Zoo.",
        highlights=["Kitain daruma market", "Plan A: curry and the storehouse street", "Plan B: quokkas and capybaras at the zoo"],
        home="16:58 old town, 16:14 with the zoo", budget="about ¥4,500 old town, ¥4,300 with the zoo",
        why_title="How the day works",
        why=("Both plans start with Kitain's daruma market at 9:00, on its only day of the year. "
             "Pick one there by 10:35. Plan A stays in the old town with a curry lunch and is home at 16:58. "
             "Plan B takes the train to Saitama Children's Zoo for the quokkas and the capybara hot bath, and is home at 16:14."),
        plan_note="Trains are for Sun Jan 3. Both plans share the morning. Walking times are estimates.",
        plans=[dict(title="Two plans after the market, pick by 10:35", steps=[
            ("", "Plan A, old town", "Curry at 11:30, the storehouse street, candy alley and Hikawa Shrine. Home at 16:58."),
            ("", "Plan B, the zoo", "Walk to Kawagoe station at 10:35 for the 11:06 to Takasaka. Home at 16:14."),
        ])],
    )
    t["events"] = list(t["events"]) + ["Saitama Children's Zoo (Plan B): the capybaras' winter hot bath, about 14:00."]
    t["budget_lines"] = [
        ("Myogadani to Kawagoe and back, Plan A", "¥1,318"),
        ("Trains for Plan B: ¥659 there, ¥324 to Takasaka, ¥848 home", "¥1,831"),
        ("Zoo entry, Plan B", "¥900"),
        ("Kitain halls and 500 Rakan (fee not found)", "a few hundred yen"),
        ("Lunch + snacks", "about ¥2,000"),
    ]
    t["sights"] = list(t["sights"]) + [("Saitama Children's Zoo (Plan B)", "Quokkas outdoors until 13:00, capybara bath about 14:00", "¥900")]
    t["watch"] = [w for w in t["watch"] if "Restaurant hours" not in w] + [
        "Restaurant hours over New Year weren't all confirmed, including the zoo's Restaurant Gazebo. Have a second choice in mind.",
        "I couldn't find the Jan 3 times of the bus from Takasaka to the zoo. Walking takes about 30 minutes.",
        "The capybaras may skip their bath on a warm day.",
    ]
