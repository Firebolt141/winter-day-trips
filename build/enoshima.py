# -*- coding: utf-8 -*-
# Thu Dec 31 2026: Enoshima Aquarium first, shirasu lunch on Enoshima, home before the evening rain.
# Replaces the old Kamakura + Enoshima day. The page keeps its address, kamakura-enoshima.html.
# Trains read for Dec 31 on Yahoo! Transit on Dec 30. Aquarium hours, prices and the Dec 31 show
# schedule read on the aquarium's own site (enosui.com) on Dec 30. Tobiccho hours read on Gurunavi on Dec 30.
import urllib.parse
from data import IMG
import stops
from stops import PH, FOOD, PLACE, _entry
from rides import LINES, RIDES, POINTS, SLUGS, ride
from book import BOOK

S = "kamakura-enoshima"
LINES.setdefault("JT", ("sq", "#f68b1e", "JT", "JR Tokaido Line"))

# file: (author, licence, width). Read from the Commons API on Dec 30 2026.
stops.LIC.update({
    "New_Enoshima_Aquarium.JPG": ("Abasaa", "Public domain", 2048),
    "新江ノ島水族館20190626-P1030512.jpg": ("くろふね", "CC BY 4.0", 1600),
    "Main_fish_tank_at_Enoshima_Aquarium.jpg": ("Syced", "CC0", 4080),
    "Jellyfish_Fantasy_Hall_at_Enosui.jpg": ("Miyuki Meinaka", "CC BY-SA 4.0", 4608),
    "新江ノ島水族館_くらげ_-_panoramio.jpg": ("baggio4ever", "CC BY 3.0", 3648),
    "Dolphin_show01.jpg": ("Masayuki Takaku", "CC BY 2.0", 1249),
    "Enoshima_aquarium,_Fujisawa,_Japan_(7906049).jpg": ("pelican", "CC BY-SA 2.0", 1360),
    "Enoshima_Aquarium-_Two_Humboldt_penguins_placed_in_a_separate_enclosurefor_pairing,_but_show_preseeter_says_they_hate_each_other.jpg": ("Syced", "CC0", 4080),
    "Shinkai_2000_at_Enoshima_Aquarium_2.jpg": ("Syced", "CC0", 4080),
})
PH.update({k: _entry(f, c) for k, (f, c) in {
    "eno_out": ("新江ノ島水族館20190626-P1030512.jpg", "Enoshima Aquarium, June 2019"),
    "eno_tank": ("Main_fish_tank_at_Enoshima_Aquarium.jpg", "The big Sagami Bay tank, where the Fins diving show runs"),
    "eno_jelly": ("Jellyfish_Fantasy_Hall_at_Enosui.jpg", "Jellyfish Fantasy Hall, where the projection show runs"),
    "eno_jelly2": ("新江ノ島水族館_くらげ_-_panoramio.jpg", "Jellyfish at Enoshima Aquarium"),
    "eno_dolphin": ("Dolphin_show01.jpg", "A dolphin show at Enoshima Aquarium, an older photo"),
    "eno_dolphin2": ("Enoshima_aquarium,_Fujisawa,_Japan_(7906049).jpg", "A dolphin at Enoshima Aquarium"),
    "eno_penguin": ("Enoshima_Aquarium-_Two_Humboldt_penguins_placed_in_a_separate_enclosurefor_pairing,_but_show_preseeter_says_they_hate_each_other.jpg", "Humboldt penguins at Enoshima Aquarium"),
    "eno_shinkai": ("Shinkai_2000_at_Enoshima_Aquarium_2.jpg", "Shinkai 2000, a real deep-sea submarine on show inside"),
}.items()})
PLACE.update({"eno_out"})

Q = lambda s: urllib.parse.quote(s)


def walk(a, b):
    return f"https://www.google.com/maps/dir/?api=1&origin={Q(a)}&destination={Q(b)}&travelmode=walking"


def search(q):
    return f"https://www.google.com/maps/search/?api=1&query={Q(q)}"


ST, AQ, TOB, SHR = "片瀬江ノ島駅", "新江ノ島水族館", "しらす問屋 とびっちょ 江の島本店", "江島神社 辺津宮"

STEPS = [
    ("09:00", "Myogadani 9:00 → Katase-Enoshima 10:36", "茗荷谷→池袋→新宿→藤沢→片瀬江ノ島", "", ST, "go"),
    ("10:36", "Katase-Enoshima station 10:36 → aquarium 10:45", "片瀬江ノ島駅→新江ノ島水族館", "", walk(ST, AQ), "go"),
    ("10:45", "Into Enoshima Aquarium", "新江ノ島水族館", "", search(AQ), "see"),
    ("11:10", "Jellyfish projection, then the Fins diving show", "海月の宇宙・ダイビングショー「Fins」", "", search(AQ), "see"),
    ("12:00", "Dolphin show Wave", "イルカショー「Wave」", "", search(AQ), "see"),
    ("12:45", "Fish time at the big tank, then a last look round", "トリーターとおさかなのふれあいタイム", "", search(AQ), "see"),
    ("13:15", "Aquarium 13:15 → Tobiccho 13:35", "新江ノ島水族館→江の島弁天橋→とびっちょ", "", walk(AQ, TOB), "go"),
    ("13:35", "Shirasu lunch at Tobiccho", "しらす問屋 とびっちょ 江の島本店", "", search(TOB), "eat"),
    ("14:30", "Easy walk up to Enoshima Shrine (optional)", "江島神社", "", search(SHR), "see"),
    ("15:35", "Enoshima 15:35 → Katase-Enoshima station 15:55", "江の島→片瀬江ノ島駅", "", walk(SHR, ST), "go"),
    ("15:58", "Katase-Enoshima 15:58 → Myogadani 17:20", "片瀬江ノ島→藤沢→東京→茗荷谷", "", "茗荷谷駅", "go"),
    ("17:20", "Home before the rain", "帰宅", "", "", "tip"),
]
L = {"09:00": ("train", "1h36, three changes", "¥1,026"),
     "10:36": ("walk", "about 5 min", "Free"),
     "13:15": ("walk", "about 20 min, over the bridge", "Free"),
     "15:35": ("walk", "about 20 min", "Free"),
     "15:58": ("train", "1h22, two changes", "¥1,379")}

MYO, IKE, SHJ, FUJ = ("Myogadani", "茗荷谷"), ("Ikebukuro", "池袋"), ("Shinjuku", "新宿"), ("Fujisawa", "藤沢")
KAT, TOK = ("Katase-Enoshima", "片瀬江ノ島"), ("Tokyo", "東京")
M_IKE = ("Ikebukuro-bound", "池袋行")

RIDE = {
    "09:00": [
        ride("M", "9:00", MYO, IKE, "9:05", M_IKE, "Platform 2", "23", "Ride at the front or in the middle. It gets in at platform 1."),
        ride("JY", "9:11", IKE, SHJ, "9:20", ("For Shinjuku and Shibuya", "新宿・渋谷方面"), "Platform 6", "13", "Inner loop. It gets in at platform 14. Follow the Odakyu Line signs."),
        ride("OH", "9:30", SHJ, FUJ, "10:26", ("Fujisawa-bound", "藤沢行"), "Platform 5", "01",
             "It starts at Shinjuku, so you should get a seat. It gets in at platform 1.", name="Odakyu Line, rapid express 快速急行"),
        ride("OE", "10:30", FUJ, KAT, "10:36", ("Katase-Enoshima-bound", "片瀬江ノ島行"), "Platform 4", "13",
             "It starts at Fujisawa. It gets in at platform 2.", name="Odakyu Enoshima Line"),
    ],
    "15:58": [
        ride("OE", "15:58", KAT, FUJ, "16:05", ("Fujisawa-bound", "藤沢行"), "Platform 2", "16",
             "It starts here. Ride in the middle or at the back. It gets in at platform 4.", name="Odakyu Enoshima Line"),
        ride("JT", "16:09", FUJ, TOK, "16:58", ("Takasaki-bound", "高崎行"), "Platform 3", "08",
             "A 4 minute change from Odakyu to JR. It gets in at platform 7. Cars 4 and 5 are Green Cars, which cost extra.",
             name="JR Tokaido Line (Ueno-Tokyo Line)"),
        ride("M", "17:09", TOK, MYO, "17:20", M_IKE, "Platform 2", "17"),
    ],
}
PTS = {
    "09:00": ["Tap in with Suica or PASMO. No pass is needed.",
              "On the Odakyu, check that the train says Fujisawa (藤沢).",
              ("Other way", "Via Tokyo and JR: 9:00 Marunouchi Line to Tokyo, 9:26 JR Tokaido Line to Fujisawa, same 10:30 Odakyu. Same arrival, ¥1,379."),
              ("Cheaper", "9:05 Marunouchi Line straight to Shinjuku, 9:49 Odakyu rapid express, Katase-Enoshima at 10:56. ¥858.")],
    "10:36": ["Follow the signs to the aquarium. It's on the beach road, a few minutes away.",
              "Doors opened at 9:00, so there's no queue to beat."],
    "10:45": [("Tickets", "¥2,800 for adults at the window. Cash, cards, Suica or PASMO and QR payments are listed."),
              ("Open", "9:00 to 17:00 on Dec 31, last entry 16:00."),
              ("Dolphin handshake", "11:00, only if you booked it. Meet at 10:55 at the Dolphin Show Stadium 2F, in front of Stadium Cafe. Late arrivals can't join."),
              ("New Year", "Kadomatsu and lucky sea creatures are on show from Dec 26, plus sheep-themed creatures for 2027.")],
    "11:10": [("Jellyfish", "海月の宇宙, a 5 minute projection show in the Jellyfish Fantasy Hall. It runs every hour at :10 until 16:10."),
              ("Fins", "11:15, a 15 minute diving show in the big Sagami Bay tank."),
              ("Also inside", "Shinkai 2000, a real deep-sea submarine.")],
    "12:00": [("Show", "Wave, about 15 minutes, at the Dolphin Show Stadium."),
              ("Seats", "Be there 10 to 15 minutes early for a good seat. The front rows can get splashed."),
              ("Other times", "13:30 and 14:45. There's also one at 10:30, too early for you.")],
    "12:45": [("Fish time", "About 10 minutes at the Sagami Bay tank, with the aquarium's divers."),
              ("Then", "Penguins, sea turtles and the touch pools at your own pace. Leave about 13:15.")],
    "13:15": ["Along the beach road and over Enoshima Benten Bridge to the island.", "Windy on the bridge, so zip up."],
    "13:35": [("Eat", "Shirasu-don, a rice bowl of baby sardines. Boiled kama-age shirasu is the warm one."),
              ("Cost", "About ¥1,500 a head on average."),
              ("Open", "Listed as 11:00 to 21:00 with no regular closing day. Its page lists no year-end hours."),
              ("Pay", "Cards, Suica, PASMO and Apple Pay are listed."),
              ("Queue", "Expect one at lunch on a holiday.")],
    "14:30": [("See", "Up the Benzaiten shopping street to the first of Enoshima's three shrines. Free."),
              ("Effort", "Stairs most of the way. The paid Escar escalators run beside them."),
              ("Leave by", "15:35 for the 15:58 train."),
              ("Tired?", "Skip it and take a slow walk back along the bridge instead.")],
    "15:35": ["Back over the bridge the way you came."],
    "15:58": ["The change at Fujisawa is only 4 minutes, through the gates from Odakyu to JR.",
              "If you miss it, take the next Tokaido Line train to Tokyo and check your train app."],
    "17:20": ["Rain is forecast from about 18:00, so you're home with time to spare."],
}
SHOTS = {
    "10:45": ["eno_out", "eno_penguin"],
    "11:10": ["eno_jelly", "eno_jelly2", "eno_tank", "eno_shinkai"],
    "12:00": ["eno_dolphin", "eno_dolphin2"],
    "12:45": ["eno_tank"],
    "13:35": ["shirasudon", "enoshima"],
    "14:30": ["enoshima_shrine"],
}


def apply(trips, stop_map, legs):
    for k in [k for k in RIDES if k[0] == S]:
        del RIDES[k]
    for k in [k for k in POINTS if k[0] == S]:
        del POINTS[k]
    for k in [k for k in legs if k[0] == S]:
        del legs[k]
    SLUGS.add(S)
    RIDES.update({(S, k): v for k, v in RIDE.items()})
    POINTS.update({(S, k): v for k, v in PTS.items()})
    legs.update({(S, k): v for k, v in L.items()})
    for key, f, cap in (("eno_hero", "New_Enoshima_Aquarium.JPG", "Enoshima Aquarium, on the beach at Katase"),
                        ("eno_jelly_big", "Jellyfish_Fantasy_Hall_at_Enosui.jpg", "Jellyfish Fantasy Hall at Enoshima Aquarium"),
                        ("eno_tank_big", "Main_fish_tank_at_Enoshima_Aquarium.jpg", "The Sagami Bay tank at Enoshima Aquarium")):
        big = _entry(f, cap)
        big["src"] = big["src"].replace("/500px-", "/960px-")
        IMG[key] = big
    stop_map[S] = {k: v[0] for k, v in SHOTS.items()}
    FOOD[S] = ["shirasudon"]
    BOOK[S] = [
        ("Dolphin handshake at 11:00 (optional)", "optional",
         "Yours to book if you want it, on the aquarium's booking site by card. ¥800 each, first 15 people, age 4 and up. "
         "Booking closes 15 minutes before the start and may already be full. No umbrellas even in rain, so wear something that can get wet. Admission is extra."),
        ("Aquarium tickets", "none", "Pay at the window on the day."),
        ("Trains and lunch", "none", "Tap in with Suica or PASMO. Tobiccho is walk-in, so expect a queue."),
    ]
    t = next(x for x in trips if x["slug"] == S)
    order = t["order"]
    t.clear()
    t.update(dict(
        slug=S, order=order, name="Enoshima Aquarium", ja="新江ノ島水族館", date="Thu Dec 31", backup="None", kind="Aquarium day",
        tagline="Jellyfish, a diving show and the noon dolphin show, then shirasu on Enoshima and home by 17:20.",
        hero="eno_hero", gallery=["eno_jelly_big", "eno_tank_big"], shots=SHOTS, timeline=STEPS,
        highlights=["Jellyfish projection", "Noon dolphin show", "Shirasu lunch on Enoshima"],
        budget="about ¥6,700", leave="9:00 from Myogadani", home="17:20 at Myogadani",
        checked="Dec 30, 2026", booked_on="Dec 30",
        foot_note="Trains, aquarium hours, prices and show times were checked on Dec 30, 2026, for Dec 31. The aquarium says shows can change or be cancelled, so check the board at the entrance.",
        plan_note="Trains are for Dec 31, read on Yahoo! Transit on Dec 30. Walking times are estimates.",
        why_title="How the day works",
        why=("You get to the aquarium at about 10:45, with nothing to rush for. The jellyfish show, the Fins diving show and the noon dolphin show "
             "follow each other inside the same building. Lunch is on the island after the shows, the shrine walk is free and optional, "
             "and the 15:58 gets you home at 17:20, before the evening rain."),
        events=[
            "New Year at the aquarium: kadomatsu, lucky sea creatures and sheep-themed creatures for 2027, from Dec 26.",
            "Dec 31's schedule also lists a frozen deep-sea specimen to touch and a pearl extraction experience. Check prices there.",
            "Raw shirasu isn't served from January to mid-March, so Dec 31 is one of the last days for it, if there's any left.",
        ],
        plans=[dict(title="If you want to change the day", steps=[
            ("", "Stay longer at the aquarium", "Skip the shrine walk. More dolphin shows at 13:30 and 14:45, sea lion feeding at 14:00 (paid), penguin feeding at 15:45 and a short dolphin show at 16:00. It closes at 17:00. Check your train app for a later train."),
            ("", "Tobiccho queue too long", "Tobiccho has a second shop on the Benzaiten shopping street (弁財天仲見世通り店). I didn't check its hours."),
            ("", "Slow start", "Leave Myogadani at 9:05 for the cheap way via Shinjuku. You're in at 10:56 and still make the 11:10 jellyfish show."),
            ("", "Tired after lunch", "Skip the shrine and take an earlier train home."),
        ])],
        budget_lines=[
            ("Trains to Katase-Enoshima", "¥1,026"),
            ("Trains home", "¥1,379"),
            ("Aquarium, adult", "¥2,800"),
            ("Lunch at Tobiccho (listed average)", "about ¥1,500"),
            ("Dolphin handshake (optional)", "¥800"),
        ],
        sights=[
            ("Enoshima Aquarium", "9:00 to 17:00 on Dec 31, last entry 16:00", "¥2,800 adults"),
            ("Dolphin show Wave", "10:30, 12:00, 13:30, 14:45", "In the ticket"),
            ("Jellyfish projection", "Every hour at :10, 10:10 to 16:10", "In the ticket"),
            ("Diving show Fins", "11:15 and 14:00", "In the ticket"),
            ("Enoshima Shrine", "Daytime", "Free"),
        ],
        food=[
            ("Tobiccho Enoshima main shop", "しらす問屋 とびっちょ 江の島本店", "Enoshima 1-6-7, on the island",
             "Shirasu-don, raw or boiled, about ¥1,500 a head.", "Listed as 11:00 to 21:00. Year-end hours not listed", search(TOB)),
        ],
        watch=[
            "Show times can change or be cancelled on the day. Check the board at the entrance.",
            "The change at Fujisawa on the way home is only 4 minutes.",
            "Raw shirasu may run out. Boiled is always the backup.",
            "Rain is forecast from about 18:00, so take an umbrella.",
        ],
        weather="Forecast read Dec 30 for Fujisawa: sunny until early afternoon, up to 11°C, cloudy by 15:00 and rain from about 18:00. It's windy on the bridge to the island, so bring a warm layer and an umbrella.",
    ))
