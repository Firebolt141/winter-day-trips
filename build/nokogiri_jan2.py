# -*- coding: utf-8 -*-
# Sat Jan 2 2027: Nokogiriyama, moved from Fri Jan 1 for the wind and rain forecast. Jan 1 is a slow day at home.
# Trains read for Jan 2 on Yahoo! Transit on Dec 31 (JR timetable, January 2027 issue).
# Forecast: tenki.jp for Futtsu, issued Dec 31 13:00. Hours: maruchiba.jp (ropeway, Nihonji), nihonji.jp notices,
# Gurunavi (The Fish, Ryoshi-ryori Kanaya), all read Dec 31.
import urllib.parse
from stops import FOOD
from rides import RIDES, POINTS, SLUGS, ride
from book import BOOK

S = "nokogiri"
SLOW = {"Jan 1": "Slow day"}
# Jan 2 is the Hodosan hike now (user, Jan 1). This plan stays reachable as a saved trip.
Q = lambda s: urllib.parse.quote(s)


def walk(a, b):
    return f"https://www.google.com/maps/dir/?api=1&origin={Q(a)}&destination={Q(b)}&travelmode=walking"


def search(q):
    return f"https://www.google.com/maps/search/?api=1&query={Q(q)}"


ST, FISH, RW = "浜金谷駅", "ザ・フィッシュ 金谷", "鋸山ロープウェー 山麓駅"

STEPS = [
    ("08:30", "Myogadani 8:30 → Hamakanaya 11:08", "茗荷谷→東京→木更津→浜金谷", "", ST, "go"),
    ("11:08", "Hamakanaya station 11:08 → The Fish 11:13", "浜金谷駅→ザ・フィッシュ", "", walk(ST, FISH), "go"),
    ("11:15", "Warm seafood lunch at The Fish", "ザ・フィッシュ", "", search(FISH), "eat"),
    ("12:15", "The Fish 12:15 → ropeway 12:25", "ザ・フィッシュ→鋸山ロープウェー", "", walk(FISH, RW), "go"),
    ("12:30", "Ropeway up", "鋸山ロープウェー", "", search("鋸山ロープウェー 山頂駅"), "see"),
    ("12:45", "Nihonji temple grounds", "日本寺", "", search("日本寺 鋸山"), "see"),
    ("13:00", "Jigoku-nozoki lookout", "地獄のぞき", "", search("地獄のぞき"), "see"),
    ("13:45", "Hyakushaku Kannon", "百尺観音", "", search("百尺観音"), "see"),
    ("14:30", "Nihonji Daibutsu", "日本寺 大仏", "", search("日本寺 大仏"), "see"),
    ("15:30", "Ropeway down, then walk to the station", "鋸山ロープウェー→浜金谷駅", "", walk(RW, ST), "go"),
    ("16:01", "Hamakanaya 16:01 → Myogadani 18:24", "浜金谷→君津→錦糸町→御茶ノ水→茗荷谷", "", "茗荷谷駅", "go"),
]
L = {"08:30": ("train", "2h38, two changes", "¥2,268"),
     "11:08": ("walk", "about 5 min", "Free"),
     "12:15": ("walk", "about 10 min", "Free"),
     "12:30": ("cable", "about 4 min", "¥1,200 return"),
     "15:30": ("walk", "about 8 min from the ropeway", "Free"),
     "16:01": ("train", "2h23, three changes", "¥2,268")}

MYO, TOK, KIS, KANA = ("Myogadani", "茗荷谷"), ("Tokyo", "東京"), ("Kisarazu", "木更津"), ("Hamakanaya", "浜金谷")
KIM, KIN, OCH = ("Kimitsu", "君津"), ("Kinshicho", "錦糸町"), ("Ochanomizu", "御茶ノ水")

RIDE = {
    "08:30": [
        ride("M", "8:30", MYO, TOK, "8:42", ("Honancho-bound", "方南町行"), "Platform 1", "23", "13 minutes to change. The Sobu rapid platforms are deep underground, about 5 minutes on foot."),
        ride("JO", "8:55", TOK, KIS, "10:18", ("Kimitsu-bound", "君津行"), "Sobu underground platform 3", "19",
             "It starts at Tokyo, so you should get a seat. Cars 4 and 5 are Green Cars, which cost extra.", name="JR Sobu rapid and Uchibo Line"),
        ride("UCH", "10:30", KIS, KANA, "11:08", ("Kazusa-Ichinomiya-bound", "上総一ノ宮行"), "Platform: check the board", "",
             "It starts at Kisarazu, so there's time to find it."),
    ],
    "16:01": [
        ride("UCH", "16:01", KANA, KIM, "16:29", ("Kisarazu-bound", "木更津行"), "Platform 2", ""),
        ride("JO", "16:35", KIM, KIN, "17:57", ("Kurihama-bound", "久里浜行"), "Platform: check the board", "",
             "Rapid. It starts at Kimitsu, so you should get a seat. It gets in at platform 3.", name="JR Uchibo and Sobu rapid line"),
        ride("JB", "18:01", KIN, OCH, "18:10", ("Mitaka-bound", "三鷹行"), "Platform 1", "", "A 4 minute change, down to the yellow local line. It gets in at platform 2."),
        ride("M", "18:18", OCH, MYO, "18:24", ("Ikebukuro-bound", "池袋行"), "Platform 2", "20"),
    ],
}
PTS = {
    "08:30": ["Tap in with Suica or PASMO. No seat fee.",
              ("Later and comfier", "8:55 from Myogadani, Sobu local from Ochanomizu 9:09 to Kinshicho, then the Shinjuku Sazanami 3 limited express 9:25 from platform 4, Hamakanaya 10:54 with no more changes. ¥2,268 plus ¥1,580 for a reserved seat, bought ahead."),
              ("Earlier", "7:40 from Myogadani, Tokyo 8:04, Kisarazu 9:21, change to the 9:31, Hamakanaya 10:10. ¥2,268.")],
    "11:08": ["The Fish is by the Kanaya ferry terminal, on the sea side of the station."],
    "11:15": [("Eat", "Warm dishes include a fried horse mackerel and sashimi set, and shrimp and conger eel tempura bowls."),
              ("Cost", "About ¥1,500 a head at lunch."),
              ("Open", "Listed as 11:00 to 17:30, no regular closing day, longer hours on weekends and holidays. No New Year note on its page."),
              ("Pay", "Cards, Suica, PASMO and PayPay are listed."),
              ("Backup", "Ryoshi-ryori Kanaya: open Jan 2 (closed only Dec 31 and Jan 1), 10:00 to 18:00, about 5 minutes away by car. It lists free pickup from the station if you call ahead.")],
    "12:15": ["Back past the station to the foot of the ropeway."],
    "12:30": [("Fare", "¥1,200 return, bought at the window."),
              ("Open", "Winter hours 9:00 to 16:00, every day."),
              ("Wind", "It can stop in rough weather. Jan 2's forecast has a steady breeze, so check the board at the bottom.")],
    "12:45": [("Fee", "¥700 at the North gate, near the top station."),
              ("Open", "9:00 to 16:00, last entry 15:00."),
              ("Path", "Steep stone steps all the way. The old path up from the Omotesando side is closed after a rockfall, so the ropeway is the way in.")],
    "13:00": ["The ledge over the old quarry, with Tokyo Bay below. On a clear day you can see Mt Fuji.",
              "A queue forms to step out on holidays."],
    "13:45": ["A Kannon about 30 m tall, carved into the quarry wall. It's free once you're inside."],
    "14:30": ["Japan's largest stone-carved Buddha, about 31 m tall, on the lower slope.",
              "From here it's a steady climb back up. Be at the top station by 15:30."],
    "15:30": ["Ride down by 15:45 at the latest, since the ropeway stops at 16:00.",
              "About 8 minutes on foot to Hamakanaya station."],
    "16:01": ["Sunset is 16:39, so you'll see it from the train along the bay.",
              ("Seat home", "The Shinjuku Sazanami 4 leaves Hamakanaya at 16:25 and gets you home at 18:20, no change until Kinshicho. ¥1,580 extra for a reserved seat."),
              "If you miss the 16:01, the 16:25 is the next way home."],
}
SHOTS = {"11:15": "kaisendon", "12:30": "noko_ropeway", "12:45": "noko_quarry", "13:00": "noko_jigoku2",
         "13:45": "hyakushaku", "14:30": "noko_daibutsu2"}


def apply(trips, stop_map, legs):
    from rides import LINES
    LINES.setdefault("JB", ("sq", "#ffd400", "JB", "JR Sobu Line (local)"))
    for d in (RIDES, POINTS, legs):
        for k in [k for k in d if k[0] == S]:
            del d[k]
    SLUGS.add(S)
    RIDES.update({(S, k): v for k, v in RIDE.items()})
    POINTS.update({(S, k): v for k, v in PTS.items()})
    legs.update({(S, k): v for k, v in L.items()})
    stop_map[S] = dict(SHOTS)
    FOOD[S] = ["kaisendon", "kanaya", "onigiri"]
    BOOK[S] = [
        ("Nothing to book", "none",
         "The ropeway and Nihonji are paid on the day. The local trains need no booking: tap in with Suica or PASMO. Lunch is walk-in."),
        ("Shinjuku Sazanami seat (optional)", "optional",
         "Only if you want the later, faster train out (9:25 from Kinshicho) or back (16:25). ¥1,580 for a reserved seat each way, bought ahead."),
    ]
    t = next(x for x in trips if x["slug"] == S)
    keep = {k: t[k] for k in ("order", "hero", "gallery", "ja", "name") if k in t}
    t.clear()
    t.update(keep)
    t.update(dict(
        slug=S, order=9, date="Date not set", backup="", kind="Day trip",
        tagline="Lunch by the port, then the ropeway up to a cliff-edge lookout and two giant stone carvings, with Mt Fuji across the bay.",
        timeline=STEPS, leave="8:30 from Myogadani", home="18:24 at Myogadani", budget="about ¥8,000",
        checked="Dec 31, 2026",
        highlights=["Warm seafood lunch by the port", "Ropeway up", "Jigoku-nozoki lookout"],
        foot_note="Trains, the forecast and hours were checked on Dec 31, 2026, for Sat Jan 2. New Year trains and hours can change, so check again on the day.",
        plan_note="Trains are for Sat Jan 2, read on Yahoo! Transit on Dec 31. Walking times are estimates.",
        why_title="How the day works",
        why=("You leave at 8:30, not 6:34, and the first train from Tokyo starts there, so you sit the whole way. "
             "Lunch comes first, right after the train, then the ropeway and an unhurried two and a half hours in the temple grounds. "
             "You're down by 15:45 and on the 16:01 home, watching the sunset over the bay."),
        events=[
            "Nihonji is a working temple, so expect New Year visitors at the gates.",
            "The ropeway closes for maintenance Jan 12 to Feb 5, so Jan 2 is fine.",
            "Saved for later: Jan 2 went to the Hodosan hike, since you've done this one before. Times were checked for Sat Jan 2.",
        ],
        plans=[dict(title="If you want to change the day", steps=[
            ("", "Later, with a seat", "Leave at 8:55 and take the Shinjuku Sazanami 3 from Kinshicho, in at 10:54. ¥1,580 extra for a reserved seat."),
            ("", "Earlier", "Leave at 7:40, in at 10:10. Do the temple first and eat lunch at about 13:30."),
            ("", "Windy at the top", "If the ropeway is stopped, The Fish and Kanaya port are by the station, and the 16:01 still gets you home."),
            ("", "Tired after the Kannon", "Skip the Daibutsu and ride down early. Trains toward Kisarazu leave about once an hour."),
        ])],
        budget_lines=[
            ("Myogadani to Hamakanaya and back", "¥4,536"),
            ("Nokogiriyama Ropeway return", "¥1,200"),
            ("Nihonji entry", "¥700"),
            ("Lunch at The Fish (listed average)", "about ¥1,500"),
            ("Reserved seat on the Shinjuku Sazanami (optional, each way)", "¥1,580"),
        ],
        sights=[
            ("Nokogiriyama Ropeway", "Winter 9:00 to 16:00, every day. Closed Jan 12 to Feb 5", "¥1,200 return"),
            ("Nihonji", "9:00 to 16:00, last entry 15:00", "¥700"),
        ],
        food=[
            ("The Fish", "ザ・フィッシュ", "By the Kanaya ferry terminal, 5 min from the station",
             "Fried horse mackerel sets and tempura bowls, about ¥1,500.", "Listed as 11:00 to 17:30. New Year hours not listed", search(FISH)),
            ("Ryoshi-ryori Kanaya", "漁師料理かなや", "About 5 min by car from the station",
             "Seafood with about 150 dishes, including a giant shrimp tempura bowl. About ¥1,500 at lunch.", "10:00 to 18:00. Closed only Dec 31 and Jan 1", search("漁師料理かなや")),
            ("Convenience store near Hamakanaya", "浜金谷駅 周辺", "Station area",
             "Onigiri and hot drinks as a backup.", "Hours not checked", search(ST)),
        ],
        watch=[
            "Nihonji is steep stone steps all the way. Wear shoes with grip.",
            "The ropeway stops at 16:00, so be at the top station by 15:45.",
            "Trains toward home leave Hamakanaya about once an hour, so don't miss the 16:01.",
            "New Year trains can change, so check the times again on the morning.",
        ],
        weather="Forecast for Futtsu issued Dec 31 at 13:00 (tenki.jp): sunny all day, 0% chance of rain, 6°C at 9:00 and 9°C at noon. A steady west-southwest wind of 7 to 8 m/s, stronger on the top. Bring a windproof layer, gloves and a hat.",
    ))
