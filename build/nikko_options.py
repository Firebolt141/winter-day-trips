# -*- coding: utf-8 -*-
# Dec 27 2026: Nikko as one plan. Lake Chuzenji first, then the stops on foot, ending at Kanmangafuchi.
# Every stop is free, so the only cost in Nikko is the bus pass and food.
from data import IMG
from stops import PH, FOOD
from ride_data import NIKKO_1722

P = dict(nikko="36.7478955,139.6194787", chuzenji="36.7391556,139.4996307", terrace="36.7405384,139.4926659", shinkyo="36.75337,139.6040034",
         asaya="36.7533025,139.60533", toshogu="36.7580878,139.5987466", futarasan="36.7584491,139.5964386", takinoo="36.7654404,139.5919455",
         kanman="36.7491745,139.5895987", tamozawa="36.7512,139.5915", sakaeya="36.7478007,139.6188171")


def d(a, b, mode="walking"):
    return f"https://www.google.com/maps/dir/?api=1&origin={P[a]}&destination={P[b]}&travelmode={mode}"


STEPS = [
    ("08:25", "Buy the Chuzenji Onsen free pass, then warm up", "中禅寺温泉フリーパス", "¥2,300 at the tourist center inside Tobu-Nikko station, open from 8:20. It covers today's buses, and two single tickets would cost ¥2,500. You then have time for the toilet and a hot drink. If you're ready early, the 8:45 bus reaches the lake at 9:30 and gives you 20 more minutes there.", "東武日光駅", "go"),
    ("09:05", "Tobu-Nikko 9:05 → Chuzenji Onsen 9:50", "東武バス 湯元温泉行 東武日光駅→中禅寺温泉", "Take the Tobu Bus bound for Yumoto Onsen up the Irohazaka hairpins, and get off at 中禅寺温泉.", d("nikko", "chuzenji", "transit"), "go"),
    ("09:50", "Lake Chuzenji shore", "中禅寺湖", "Free. Walk west along the water for about 10 minutes, with Mt. Nantai (男体山) rising on your right. Toki Coffee, on the way, is listed as open from 8:00 on Mondays if you need to warm up. The boats don't run in winter.", "中禅寺湖", "see"),
    ("10:15", "Lakefront Observation Terrace", "湖畔展望テラス", "Free, with the lake on one side and Mt. Nantai on the other. Stay about 30 minutes. If you'd rather have the mountain across the water, that view is from Utagahama (歌ヶ浜) on the east shore, about 20 minutes' walk from the bus stop the other way. There's time for one of the two. Expect it to be a few degrees below zero with some wind, so wear everything you brought.", "https://www.google.com/maps/search/?api=1&query=36.7405384,139.4926659&query_place_id=ChIJJ8zqYgCpH2ARxg3SJY55mR0", "see"),
    ("10:45", "Terrace 10:45 → Chuzenji Onsen stop 10:55", "湖畔展望テラス→中禅寺温泉バス停", "Back along the shore to the bus stop.", d("terrace", "chuzenji"), "go"),
    ("11:00", "Chuzenji Onsen 11:00 → Shinkyo 11:29", "東武バス 中禅寺温泉→神橋", "Covered by the pass. If you miss it, the 11:20 reaches Shinkyo at 11:49.", d("chuzenji", "shinkyo", "transit"), "go"),
    ("11:30", "Shinkyo 11:30 → Asaya Resthouse 11:32", "神橋→あさやレストハウス", "It's right by the bridge.", d("shinkyo", "asaya"), "go"),
    ("11:35", "Katsu curry at Asaya Resthouse", "あさやレストハウス", "Katsu curry with salad is ¥1,670.", "https://www.google.com/maps/search/?api=1&query=36.7533025,139.60533&query_place_id=ChIJe7M6z9WmH2ARYvgMsCzLYHE", "eat"),
    ("12:20", "Asaya Resthouse 12:20 → Shinkyo 12:22", "あさやレストハウス→神橋", "Back to the bridge.", d("asaya", "shinkyo"), "go"),
    ("12:25", "Shinkyo Bridge", "神橋", "Free from the road bridge beside it, which also has the best view. Walking on it costs ¥300.", "神橋", "see"),
    ("12:40", "Shinkyo 12:40 → Toshogu 12:55", "神橋→表参道→東照宮", "Uphill on the wide cedar approach.", d("shinkyo", "toshogu"), "go"),
    ("12:55", "Toshogu from the outside", "日光東照宮", "Free up to the ticket gate: the big stone torii and the five-storey pagoda.", "日光東照宮", "see"),
    ("13:15", "Toshogu 13:15 → Futarasan 13:20", "上新道→二荒山神社", "Along the path lined with stone lanterns.", d("toshogu", "futarasan"), "go"),
    ("13:20", "Futarasan Shrine", "日光二荒山神社", "The grounds are free. You can see the front gate of Taiyuin (大猷院) next door from its ticket booth.", "日光二荒山神社", "see"),
    ("13:35", "Futarasan 13:35 → Takinoo Shrine 14:00", "行者堂→滝尾神社", "The forest path starts beside Futarasan: stone steps up to Gyojado (行者堂), then down the other side. If the steps are icy, turn back and go straight to Kanmangafuchi.", d("futarasan", "takinoo"), "go"),
    ("14:00", "Takinoo Shrine and Shiraito Falls", "滝尾神社・白糸の滝", "Free. A quiet shrine deep in the cedars, with a small waterfall by the entrance and a torii you toss pebbles through for luck.", "滝尾神社 日光", "see"),
    ("14:20", "Takinoo 14:20 → Kanmangafuchi 15:10", "滝尾神社→西参道→慈雲寺→憾満ヶ淵", "About 50 minutes and mostly downhill: back past Futarasan, down the Nishisando approach, across the river and in through the Jiunji temple gate.", d("takinoo", "kanman"), "go"),
    ("15:10", "Kanmangafuchi Abyss", "憾満ヶ淵・化け地蔵", "Free and always open. About 70 stone Jizo in red hats line the path above a lava-rock gorge. You have 40 minutes here, walking one way from the Jiunji gate toward Dainichi bridge. Sunset is 16:32.", "憾満ヶ淵", "see"),
    ("15:50", "Kanmangafuchi 15:50 → Tamozawa bus stop 16:05", "大日橋→田母沢御用邸記念公園", "Carry on along the river path and cross at Dainichi bridge (大日橋).", d("kanman", "tamozawa"), "go"),
    ("16:06", "Tamozawa about 16:06 → Tobu-Nikko 16:16", "東武バス 田母沢御用邸記念公園→東武日光駅", "Covered by the pass. The next one is 10 minutes later and arrives at 16:26. The timetable prints times only for the stop after this one, so be here by 16:05.", d("tamozawa", "nikko", "transit"), "go"),
    ("16:20", "Snack at Sakaeya", "日光さかえや 揚げゆばまんじゅう本舗", "Fried yuba manju, ¥250.", "https://www.google.com/maps/search/?api=1&query=36.7478007,139.6188171&query_place_id=ChIJl4fb48-gH2ARdc92S5ajkzE", "eat"),
]
# The train home and the metro after it, since the ticket was switched to the 17:22.
BACK = [
    ("17:22", "Tobu-Nikko 17:22 → Tobu Asakusa 19:15", "東武日光→東武浅草", "", "東武日光駅", "go"),
    ("19:22", "Asakusa 19:22 → Myogadani 19:46", "浅草→茗荷谷", "", "浅草駅", "go"),
]

L = {"08:25": ("ticket", "", "¥2,300"), "09:05": ("bus", "45 min", "In pass"), "10:45": ("walk", "about 10 min", "Free"), "11:00": ("bus", "29 min", "In pass"),
     "11:30": ("walk", "about 2 min", "Free"), "12:20": ("walk", "about 2 min", "Free"), "12:40": ("walk", "about 15 min, uphill", "Free"),
     "13:15": ("walk", "about 5 min", "Free"), "13:35": ("walk", "about 25 min, some steps", "Free"), "14:20": ("walk", "about 50 min", "Free"),
     "15:50": ("walk", "about 15 min", "Free"), "16:06": ("bus", "about 10 min", "In pass")}
# First photo is the large one, the rest go in the grid under it.
SHOTS = {
    "09:50": ["nk_lake_feb", "nk_lake_pano", "nk_lake_shore", "lake_chuzenji", "nk_nantai_dec"],
    "10:15": ["nk_terrace2", "nk_terrace1"],
    "11:35": ["katsucurry"],
    "12:25": ["nk_shinkyo_jan24", "nk_shinkyo_jan09", "nk_shinkyo_river", "nk_shinkyo_snow"],
    "12:55": ["nk_pagoda_dec", "nk_torii_out", "nk_torii_pagoda"],
    "13:20": ["nk_futarasan_dec", "nk_forest_dec", "nk_futarasan_torii", "futarasan"],
    "14:00": ["nk_takinoo_gate", "nk_takinoo_jan", "nk_takinoo_luck", "nk_takinoo_falls", "nk_takinoo_cedars"],
    "15:10": ["kanman_jizo", "nk_kan_bake", "nk_kan_autumn", "nk_kan_river", "nk_kan_small", "nk_kan_river2", "nk_kan_hut"],
    "16:20": ["yuba2"],
}


def apply(trips, stop_map, legs):
    for key, src in (("nikko_kanman", "kanman_jizo"), ("nikko_pano", "nk_lake_pano")):
        big = dict(PH[src])
        big["src"] = big["src"].replace("/500px-", "/960px-")
        IMG[key] = big
    t = next(x for x in trips if x["slug"] == "nikko")
    tl = {s[0]: s for s in t["timeline"]}
    t["timeline"] = [tl["05:39"], tl["06:30"]] + STEPS + (BACK if NIKKO_1722 else [tl["18:41"], tl["20:40"]])
    keep = {k: legs[("nikko", k)] for k in ("05:39", "06:30", "18:41", "20:40")}
    for k in [k for k in legs if k[0] == "nikko"]:
        del legs[k]
    for k, v in {**keep, **L}.items():
        legs[("nikko", k)] = v
    if NIKKO_1722:
        legs[("nikko", "17:22")] = ("train", "1h53", keep["18:41"][2])
        legs[("nikko", "19:22")] = keep["20:40"]
        t["home"] = "19:46 at Myogadani"
    stop_map["nikko"] = {k: v[0] for k, v in SHOTS.items()}
    t["shots"] = SHOTS  # photo tips are now points in ride_data.py
    FOOD["nikko"] = ["katsucurry", "nk_shinkyo_river", "kenchin", "coffee", "yuba2"]
    t["highlights"] = ["Lake Chuzenji", "Shrines in the cedars", "Kanmangafuchi"]
    t["plans"] = [dict(title="If you're tired, cold or running late", steps=[
        ("", "Tired after lunch", "Skip Takinoo. From Futarasan it's about 25 minutes straight to Kanmangafuchi, so you'd be there around 14:00 with better light."),
        ("", "The bus down is late", "Skip Takinoo as well. Kanmangafuchi stays in the plan either way."),
        ("", "Snow or strong wind at the lake", "Go to the terrace, take your photos and catch the 10:30 bus down instead. It reaches Shinkyo at 10:59."),
        ("", "Extra time near the station", "The bus after yours gets in at 16:26, which gives you 10 more minutes at Kanmangafuchi and still time for a snack."),
    ])]
    t["page_hero"] = "nikko_kanman"
    t["gallery"] = ["nikko_pano", "nikko_yomeimon"]
    t["tagline"] = "Lake Chuzenji in the morning, then shrines, cedar forest and the Jizo of Kanmangafuchi on foot. Every stop is free."
    t["budget"] = "about ¥8,500"
    t["backup"] = "None, trains are booked"
    t["checked"] = "Dec 27, 2026"
    t["why_title"] = "How the day works"
    t["why"] = ("The lake comes first, while the sun is on Mt. Nantai. One bus brings you down to town, and the rest is on foot, ending with 40 minutes at Kanmangafuchi. "
                "Apart from food, the ¥2,300 bus pass is the only thing you pay for in Nikko.")
    t["budget_lines"] = [
        ("Metro from Myogadani to Asakusa and back", "¥928"),
        ("Tobu base fare, Asakusa to Tobu-Nikko and back", "¥2,800"),
        ("Chuzenji Onsen free pass, all buses", "¥2,300"),
        ("Lunch, a snack and a coffee (estimate)", "about ¥2,500"),
        ("Already paid, not in the total: express seats both ways", "¥3,700"),
    ]
    t["sights"] = [
        ("Lake Chuzenji and the observation terrace", "Always open", "Free"), ("Shinkyo Bridge", "Daytime", "Free to view, ¥300 to cross"),
        ("Futarasan Shrine grounds", "Daytime", "Free (inner garden is paid)"), ("Takinoo Shrine and Shiraito Falls", "Always open", "Free"),
        ("Toshogu, outside the ticket gate", "Daytime", "Free"), ("Kanmangafuchi Abyss", "Always open", "Free"),
    ]
    t["food"] = [
        ("Asaya Resthouse", "あさやレストハウス", "By Shinkyo bridge", "Lunch pick. Katsu curry with salad ¥1,670, curry ¥1,100, rice bowls from ¥1,450.", "Its site: 9:00 to 17:00, irregular closing days", "あさやレストハウス 日光"),
        ("Cafe Restaurant Takumi", "匠", "About a minute from Asaya, upstairs", "Backup. Hamburg steak, beef curry and omelette rice, about ¥2,000 to ¥3,000.", "Listed as 11:00 to 16:30", "https://www.google.com/maps/search/?api=1&query=36.7530083,139.6051194&query_place_id=ChIJyWCqxdWmH2ARL4vIKpMQr1E"),
        ("Furuhashi", "日光けんちん汁 古はし", "About 15 min walk below Shinkyo", "Set meals with hot kenchin soup, about ¥1,200 to ¥2,000. Worth it only if you skip Takinoo, because it's a walk back up.", "Listed as 11:00 to 14:00 on Mondays", "https://www.google.com/maps/search/?api=1&query=36.7488508,139.6118805&query_place_id=ChIJn5lCfZChH2ARme2R-VnkEfU"),
        ("Toki Coffee", "TOKI COFFEE", "Lake Chuzenji, on the way to the terrace", "Coffee and cheesecake by the lake.", "Listed as 8:00 to 15:00, closed Tue and Wed", "TOKI COFFEE 中禅寺湖"),
        ("Sakaeya", "日光さかえや", "In front of Tobu-Nikko station", "Fried yuba manju, ¥250.", "Listed as 9:30 to 17:00", "https://www.google.com/maps/search/?api=1&query=36.7478007,139.6188171&query_place_id=ChIJl4fb48-gH2ARdc92S5ajkzE"),
    ]
    t["watch"] = [
        "Your trains are fixed: 6:30 out and 17:22 back. Be at Tobu-Nikko station by about 17:10.",
        "Leave Myogadani on the 5:39. The 5:52 is the last one that works and leaves only about 14 min at Asakusa.",
        "Bus times are from Tobu's winter timetable. Tobu runs its normal weekday schedule in Nikko on Dec 28, but warns that buses can run very late when roads are busy.",
        "Shaded steps can freeze, above all on the way to Takinoo. I found no report from this week on ice in town.",
        "Bring cash. Several of the restaurants don't take cards.",
        "Many photos here were taken in snow. I couldn't confirm snow at the lake tomorrow, and I'd expect little or none in town.",
        "Walking times are estimates. You'll walk about 7 to 8 km in all.",
    ]
    t["weather"] = ("Forecast read Dec 27: clear, no rain or snow. In town it's −4°C at dawn and about 6 to 8°C in the afternoon. At the lake it's colder, with some wind. "
                    "Bring thermal layers, gloves you can work the camera in, a hat, long socks and your waterproof hiking shoes.")
