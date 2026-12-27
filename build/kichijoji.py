# -*- coding: utf-8 -*-
# Wed Dec 30 2026: MUJI and used clothes in Kichijoji, home for a break, then dinner in Nishi-Waseda.
# Trains read for this date on Yahoo! Transit on Dec 27 (JR East and Tokyo Metro both run holiday timetables).
from data import IMG
import stops
from stops import PH, FOOD, PLACE, _entry
from rides import LINES, RIDES, POINTS, SLUGS, ride
from book import BOOK

S = "kichijoji"
LINES.setdefault("F", ("ring", "#9c5e31", "F", "Fukutoshin Line"))
LINES.setdefault("JC", ("sq", "#f15a22", "JC", "JR Chuo Line rapid"))

# file: (author, licence, width). Read from the Commons API on Dec 27 2026.
stops.LIC.update({
    "吉祥寺サンロード商店街_吉祥寺駅側_(2025年).jpg": ("やねまか", "CC0", 4000),
    "吉祥寺駅南口(2025年).jpg": ("やねまか", "CC0", 4000),
    "Marui_Kichijoji.jpg": ("ITA-ATU", "CC BY-SA 3.0", 1728),
    "Clothes_and_furniture_at_the_Muji_Canal_City_store_in_Fukuoka_January_2019.jpg": ("Nick-D", "CC BY-SA 4.0", 4048),
    "Clothes_rack.jpg": ("UNIFORM Studio", "CC BY 2.0", 2400),
    "Fabric_patterns_of_vintage_clothing_in_second-hand_shop.jpg": ("MAKY.OREL", "CC0", 4000),
    "Mode_off_sakurashinmachi_branch_shop_tokyo_2014.jpg": ("Kentin", "CC BY-SA 3.0", 2736),
    "Kichijoji_Parco_April2017.jpg": ("ITA-ATU", "CC BY-SA 4.0", 2048),
    "Chicken_nanban_jetalone_in_Tsukishima,_Tokyo.jpg": ("jetalone", "CC BY 2.0", 1280),
    "Japanese_Saba_Fish_dish.jpg": ("Aneeshnl", "CC BY 4.0", 1600),
    "Benzaiten_Inokashira_Park.JPG": ("Kakidai", "CC BY-SA 3.0", 4161),
    "TokyoMetro-F11-Nishi-waseda-station-entrance-1.jpg": ("LERK", "CC BY 3.0", 2816),
    "Genghis_Khan_dish.jpg": ("Douglas Perkins", "CC0", 4000),
    "Matsuo_Jingisukan.jpg": ("Totti", "CC BY-SA 4.0", 4032),
})
PH.update({k: _entry(f, c) for k, (f, c) in {
    "kj_marui": ("Marui_Kichijoji.jpg", "Kichijoji Marui, October 2014. MUJI is on floors 6 and 7"),
    "kj_muji": ("Clothes_and_furniture_at_the_Muji_Canal_City_store_in_Fukuoka_January_2019.jpg", "Inside MUJI's Fukuoka store, January 2019. Not the Kichijoji shop"),
    "kj_rack": ("Clothes_rack.jpg", "Shirts on a clothes rack. Not one of these shops"),
    "kj_vintage": ("Fabric_patterns_of_vintage_clothing_in_second-hand_shop.jpg", "Used tops in a second-hand shop in Prague. Not one of these shops"),
    "kj_modeoff": ("Mode_off_sakurashinmachi_branch_shop_tokyo_2014.jpg", "A used clothes shop elsewhere in Tokyo, 2014. Not TreFacStyle"),
    "kj_parco": ("Kichijoji_Parco_April2017.jpg", "Kichijoji PARCO, April 2017"),
    "kj_nanban": ("Chicken_nanban_jetalone_in_Tsukishima,_Tokyo.jpg", "Chicken nanban with tartar sauce"),
    "kj_saba": ("Japanese_Saba_Fish_dish.jpg", "A set meal with grilled mackerel (saba)"),
    "kj_nw": ("TokyoMetro-F11-Nishi-waseda-station-entrance-1.jpg", "Exit 1 of Nishi-Waseda station, June 2008"),
    "kj_lamb": ("Genghis_Khan_dish.jpg", "Raw lamb and vegetables for jingisukan"),
    "kj_lamb2": ("Matsuo_Jingisukan.jpg", "Jingisukan in Hokkaido, April 2018"),
}.items()})
PLACE.update({"kj_parco", "kj_nw"})


def place(q, pid):
    return f"https://www.google.com/maps/search/?api=1&query={q}&query_place_id={pid}"


def walk(a, b):
    return f"https://www.google.com/maps/dir/?api=1&origin={a}&destination={b}&travelmode=walking"


ST, MUJI, JAM, GOO = "35.7027,139.5798", "35.7018883,139.5791704", "35.7014358,139.5785778", "35.7014672,139.5787922"
PAR, TRE, NW, LODGE = "35.7036278,139.5778361", "35.7033823,139.5846633", "35.7074,139.70899", "35.7108689,139.7121367"

STEPS = [
    ("09:40", "Myogadani 9:40 → Kichijoji 10:19", "茗荷谷→御茶ノ水→吉祥寺", "", "吉祥寺駅", "go"),
    ("10:20", "Kichijoji station 10:20 → Marui 10:25", "吉祥寺駅 公園口→丸井", "", walk(ST, MUJI), "go"),
    ("10:30", "MUJI Kichijoji Marui", "無印良品 吉祥寺マルイ", "", place(MUJI, "ChIJP0jysXa7JhURDExlOgg1wbg"), "see"),
    ("11:45", "Marui 11:45 → JAM 11:50", "丸井→七井橋通り", "", walk(MUJI, JAM), "go"),
    ("11:50", "JAM Vintage & Select", "古着屋JAM 吉祥寺店", "", place(JAM, "ChIJw1mECQDvGGARGaoOi-n0Jio"), "see"),
    ("12:20", "GOOFYS and Little Brothers", "グーフィーズ・リトルブラザーズ", "", place(GOO, "ChIJ3wkZOHvvGGARD4q6Je7AfTY"), "see"),
    ("12:50", "GOOFYS 12:50 → PARCO 13:00", "七井橋通り→吉祥寺パルコ", "", walk(GOO, PAR), "go"),
    ("13:00", "Lunch at kawara Cafe & Kitchen", "瓦 kawara CAFE&KITCHEN 吉祥寺PARCO店", "", place(PAR, "ChIJhwdBb0juGGARuUTqhJZA4Fc"), "eat"),
    ("13:50", "PARCO 13:50 → TreFacStyle 14:00", "吉祥寺パルコ→トレファクスタイル", "", walk(PAR, TRE), "go"),
    ("14:00", "TreFacStyle Kichijoji", "トレファクスタイル吉祥寺店", "", place(TRE, "ChIJnaNdQdbvGGARRDiK2iNtN-I"), "see"),
    ("14:50", "TreFacStyle 14:50 → Kichijoji station 14:57", "トレファクスタイル→吉祥寺駅", "", walk(TRE, ST), "go"),
    ("15:04", "Kichijoji 15:04 → Myogadani 15:40", "吉祥寺→御茶ノ水→茗荷谷", "", "茗荷谷駅", "go"),
    ("15:45", "Two hours at home", "ひと休み", "", "", "tip"),
    ("17:52", "Myogadani 17:52 → Nishi-Waseda 18:12", "茗荷谷→池袋→西早稲田", "", "西早稲田駅", "go"),
    ("18:12", "Nishi-Waseda 18:12 → Hitsuji no Lodge 18:20", "西早稲田駅 1番出口→羊のロッヂ", "", walk(NW, LODGE), "go"),
    ("18:30", "Lamb dinner at Hitsuji no Lodge", "羊のロッヂ", "", place(LODGE, "ChIJT-xB5ReNGGARfuoanUjs2xY"), "eat"),
    ("21:05", "Nishi-Waseda 21:05 → Myogadani 21:25", "西早稲田→池袋→茗荷谷", "", "茗荷谷駅", "go"),
]
L = {"09:40": ("train", "39 min, one change", "¥519"), "10:20": ("walk", "about 3 min", "Free"), "11:45": ("walk", "about 3 min", "Free"),
     "12:50": ("walk", "about 7 min", "Free"), "13:50": ("walk", "about 10 min", "Free"), "14:50": ("walk", "about 6 min", "Free"),
     "15:04": ("train", "36 min, one change", "¥519"), "17:52": ("train", "20 min, one change", "¥209"),
     "18:12": ("walk", "about 8 min", "Free"), "21:05": ("train", "20 min, one change", "¥209")}

MYO, OCH, KIC = ("Myogadani", "茗荷谷"), ("Ochanomizu", "御茶ノ水"), ("Kichijoji", "吉祥寺")
IKE, NIS = ("Ikebukuro", "池袋"), ("Nishi-Waseda", "西早稲田")
SLUGS.add(S)
RIDES.update({
    (S, "09:40"): [
        ride("M", "9:40", MYO, OCH, "9:46", ("Ogikubo-bound", "荻窪行"), "Platform 1", "23", "Ride in the middle or at the back. Then 10 min to change: leave the Metro station and cross the river bridge to JR."),
        ride("JC", "9:56", OCH, KIC, "10:19", ("Tachikawa-bound", "立川行"), "Platform 1", "03", "Arrives on platform 3."),
    ],
    (S, "15:04"): [
        ride("JC", "15:04", KIC, OCH, "15:26", ("Tokyo-bound", "東京行"), "Platform 4", "11", "Arrives on platform 4. Then 8 min to change, back over the bridge."),
        ride("M", "15:34", OCH, MYO, "15:40", ("Ikebukuro-bound", "池袋行"), "Platform 2", "20"),
    ],
    (S, "17:52"): [
        ride("M", "17:52", MYO, IKE, "17:57", ("Ikebukuro-bound", "池袋行"), "Platform 2", "23", "Ride at the front. You have 10 min to change."),
        ride("F", "18:07", IKE, NIS, "18:12", ("Motomachi-Chukagai-bound", "元町・中華街行"), "Platform 5", "09", "Two stops."),
    ],
    (S, "21:05"): [
        ride("F", "21:05", NIS, IKE, "21:10", ("Wakoshi-bound", "和光市行"), "Platform 2", "11", "Ride at the back. You have 10 min to change."),
        ride("M", "21:20", IKE, MYO, "21:25", ("Ogikubo-bound", "荻窪行"), "Platform 2", "25", "It starts at Ikebukuro, so you should get a seat."),
    ],
})
POINTS.update({(S, k): v for k, v in {
    "09:40": ["Take the orange rapid (快速). The special rapid (特快) skips Kichijoji, so let it go.",
              "Cars 4 and 5 are Green Cars, which cost extra.",
              "Want to be earlier? The 9:35 gets in at 10:14."],
    "10:20": ["Come out at the Park Exit (公園口) on the south side.", "The doors open at 10:30, so there's no rush."],
    "10:30": [("See", "Floors 6 and 7. It's the biggest of Kichijoji's three MUJI shops, with men's clothes, MUJI Labo and home goods."),
              ("Second-hand too", "This shop lists ReMUJI, MUJI's own reused clothes."),
              ("Sale", "Until Jan 7: warm cotton innerwear is 15% off, from ¥1,266, and the men's padded windproof jacket is ¥6,990, down ¥1,000."),
              ("Open", "10:30 to 20:00. Marui keeps normal hours on the 30th and closes on the 31st."),
              ("App", "Only the membership barcode works at the moment, so check sizes in the shop.")],
    "11:45": ["Down Nanaibashi-dori (七井橋通り), the lane that leads to Inokashira Park."],
    "11:50": [("See", "American used clothes, about 2,300 pieces, on the 2nd floor."),
              ("Open", "11:00 to 20:00 on the 30th, confirmed on its own site.")],
    "12:20": [("See", "Two used clothes shops at the same address, a minute from JAM. GOOFYS is on the ground floor."),
              ("Price", "At Little Brothers, pieces with no price tag are listed as a flat ¥2,200."),
              ("Open", "GOOFYS from 12:00, Little Brothers from 11:00."),
              ("Want more?", "iti vintage beside JAM has men's clothes on the ground floor, and Flamingo is further down the lane. Both open at 12:00."),
              ("Not confirmed", "Year-end hours of these four.")],
    "12:50": ["Back past the station to the north side."],
    "13:00": [("Eat", "Set lunches such as chicken nanban, about ¥1,200 to ¥1,400, on PARCO's 7th floor."),
              ("Open", "Listed as 11:00 to 20:00. PARCO keeps normal hours on the 30th."),
              ("Backup", "Shinpachi Shokudo, a minute away: charcoal-grilled fish sets at about ¥1,100. Listed as 7:00 to 23:00, no bookings.")],
    "13:50": ["East past the station."],
    "14:00": [("See", "Used Nike, adidas, North Face, Patagonia and Ralph Lauren, plus no-name pieces from ¥500."),
              ("Open", "10:00 to 21:00 on the 30th, confirmed on its own site."),
              ("Leave by", "14:50.")],
    "14:50": ["Back along the tracks to the station, with a few minutes to spare."],
    "15:04": ["If you miss it, the 15:11 gets you to Myogadani at 15:49.", "Still shopping? Leave Kichijoji by about 16:00 and you still get an hour at home."],
    "15:45": ["Drop the bags, shower and change.", "Leave in time for the 17:52."],
    "17:52": ["Fukutoshin Line expresses (急行) and the F Liner skip Nishi-Waseda. The 18:07 stops there.", "The 17:48 also works, with the 18:02 from Ikebukuro, and arrives at 18:07."],
    "18:12": ["Use Exit 1.", "The restaurant is at 3-19-3 Nishi-Waseda."],
    "18:30": [("Eat", "Jingisukan: lamb and vegetables on a hot grill, plus lamb chops and lamb shabu-shabu."),
              ("Cost", "About ¥5,500 a head on average."),
              ("Open", "11:45 to 22:30 on the 30th, last day before New Year, confirmed on its own site."),
              ("Table", "Dinner reservations are recommended. If nobody has booked yet, do it soon."),
              ("Pay", "Cards and PayPay are listed."),
              ("Wear", "Something washable, because you'll smell of the grill. Leave the new clothes at home.")],
    "21:05": ["Leave the restaurant by about 20:50.",
              "Later trains: 21:13 gets in at 21:30, and 21:23 at 21:40.",
              "The last one is 0:06 from Nishi-Waseda, then 0:20 from Ikebukuro, home at 0:25."],
}.items()})
SHOTS = {
    "10:30": ["kj_marui", "kj_muji"],
    "11:50": ["kj_rack"],
    "12:20": ["kj_vintage"],
    "13:00": ["kj_nanban", "kj_parco"],
    "14:00": ["kj_modeoff"],
    "18:30": ["kj_lamb", "kj_lamb2", "kj_nw"],
}
BOOK[S] = [
    ("Dinner table, if it isn't booked yet", "advisable", "Dinner reservations are recommended at Hitsuji no Lodge. Its site takes them by phone or through Tabelog, and Hot Pepper takes them online."),
    ("Shops, lunch and trains", "none", "Nothing to book. Tap in with Suica or PASMO."),
]


def apply(trips, stop_map, legs):
    for key, f, cap in (("kj_hero", "吉祥寺サンロード商店街_吉祥寺駅側_(2025年).jpg", "Sun Road, the covered arcade north of Kichijoji station, 2025"),
                        ("kj_park", "Benzaiten_Inokashira_Park.JPG", "Benzaiten temple in Inokashira Park, January 2012"),
                        ("kj_southbig", "吉祥寺駅南口(2025年).jpg", "The south side of Kichijoji station, where you come out")):
        big = _entry(f, cap)
        big["src"] = big["src"].replace("/500px-", "/960px-")
        IMG[key] = big
    for k, v in L.items():
        legs[(S, k)] = v
    stop_map[S] = {k: v[0] for k, v in SHOTS.items()}
    FOOD[S] = ["kj_nanban", "kj_saba", "kj_lamb"]
    trips.append(dict(
        slug=S, order=4.5, name="Kichijoji", ja="吉祥寺", date="Wed Dec 30", backup="None, dinner is set", kind="Shopping day",
        tagline="A slow morning of MUJI and used clothes, two hours at home, then lamb in Nishi-Waseda.",
        hero="kj_hero", gallery=["kj_southbig", "kj_park"], shots=SHOTS, timeline=STEPS,
        highlights=["MUJI, two floors", "Used clothes shops", "Lamb dinner at 18:30"],
        budget="about ¥8,400 + shopping", leave="9:40 from Myogadani", home="21:25, or later",
        checked="Dec 27, 2026",
        foot_note="Trains, shop hours and prices were checked on Dec 27, 2026, for Dec 30. Check your train app and the shops' own pages on the day.",
        plan_note="Trains are for Dec 30, when JR and Tokyo Metro both run their holiday timetables. Read on Yahoo! Transit on Dec 27. Walking times are estimates.",
        why_title="How the day works",
        why=("MUJI comes first, right as it opens and before the crowds. The used clothes shops around the corner open at 11:00 and 12:00. "
             "You're home by 15:45 with your bags, and there are two hours before you leave for dinner. Every train trip has just one change."),
        events=[
            "MUJI's year-end sale runs from Dec 25 to Jan 7.",
            "Dec 30 is the last shopping day of the year at Marui. It closes on Dec 31.",
        ],
        plans=[dict(title="If you want to change the day", steps=[
            ("", "Slow start", "Leave up to an hour later and skip TreFacStyle. MUJI is open until 20:00."),
            ("", "MUJI is out of your size", "The other two are about 5 minutes north: Loft 5F (10:30 to 20:00) and Seiyu 3F (10:00 to 20:00)."),
            ("", "Done early", "Inokashira Park is free and about 5 minutes past the used clothes shops."),
            ("", "Tired after lunch", "Skip TreFacStyle and go home from PARCO. Chuo Line trains toward Tokyo leave every few minutes."),
        ])],
        budget_lines=[
            ("Trains to Kichijoji and back", "¥1,038"),
            ("Trains to Nishi-Waseda and back", "¥418"),
            ("Lunch (estimate)", "about ¥1,400"),
            ("Dinner (listed average)", "about ¥5,500"),
            ("Shopping", "Up to you"),
        ],
        sights=[
            ("MUJI Kichijoji Marui, 6F and 7F", "10:30 to 20:00", "Normal hours on Dec 30"),
            ("JAM Vintage & Select", "11:00 to 20:00", "Dec 30 confirmed"),
            ("TreFacStyle", "10:00 to 21:00", "Dec 30 confirmed"),
            ("GOOFYS", "Listed as 12:00 to 21:00", "Dec 30 not confirmed"),
            ("Little Brothers", "Listed as 11:00 to 20:00", "Dec 30 not confirmed"),
            ("iti vintage", "Listed as 12:00 to 21:00 on weekdays", "Dec 30 not confirmed"),
            ("Flamingo Kichijoji", "Listed as 12:00 to 21:00 on weekdays", "Dec 30 not confirmed"),
        ],
        food=[
            ("kawara Cafe & Kitchen", "瓦 kawara CAFE&KITCHEN", "PARCO 7F, north side of the station", "Japanese set lunches with sofa seats, about ¥1,200 to ¥1,400.", "Listed as 11:00 to 20:00", place(PAR, "ChIJhwdBb0juGGARuUTqhJZA4Fc")),
            ("Shinpachi Shokudo", "しんぱち食堂 吉祥寺店", "A minute from PARCO", "Charcoal-grilled fish sets at about ¥1,100.", "Listed as 7:00 to 23:00. Year-end hours not confirmed", place("35.7041826,139.578225", "ChIJE_NCFgDvGGAR6qsWlMHl-GI")),
            ("Hitsuji no Lodge", "羊のロッヂ", "8 min from Nishi-Waseda Exit 1", "Lamb jingisukan, chops and shabu-shabu, about ¥5,500 a head.", "11:45 to 22:30 on Dec 30", place(LODGE, "ChIJT-xB5ReNGGARfuoanUjs2xY")),
        ],
        watch=[
            "Marui, with the big MUJI, is closed on Dec 31, so don't leave it for the next day.",
            "On the Chuo Line, take the rapid (快速), not the special rapid (特快).",
            "On the Fukutoshin Line, expresses skip Nishi-Waseda.",
            "Smaller used clothes shops may close early or take the day off at year-end. JAM and TreFacStyle are the two sure ones.",
            "Shops may be busy this close to New Year.",
        ],
        weather="Forecast read Dec 27: sunny with some cloud, 2 to 12°C, 0% chance of rain. Shops are heated, so wear layers that are quick to take off for trying things on.",
    ))
