# -*- coding: utf-8 -*-
# Dec 27 2026: Nikko as one plan. Lake Chuzenji first, then the stops on foot, ending at Kanmangafuchi.
# Every stop is free, so the only cost in Nikko is the bus pass and food.
from data import IMG
from stops import PH, FOOD

P = dict(nikko="36.7478955,139.6194787", chuzenji="36.7391556,139.4996307", terrace="36.7405384,139.4926659", shinkyo="36.75337,139.6040034",
         edokko="36.7518584,139.606983", toshogu="36.7580878,139.5987466", futarasan="36.7584491,139.5964386", takinoo="36.7654404,139.5919455",
         kanman="36.7491745,139.5895987", tamozawa="36.7512,139.5915", komachi="36.7475145,139.6178697")


def d(a, b, mode="walking"):
    return f"https://www.google.com/maps/dir/?api=1&origin={P[a]}&destination={P[b]}&travelmode={mode}"


STEPS = [
    ("08:25", "Buy the Chuzenji Onsen free pass, then warm up", "中禅寺温泉フリーパス", "¥2,300 at the tourist center inside Tobu-Nikko station, open from 8:20. It covers today's buses, and two single tickets would cost ¥2,500. You then have time for the toilet and a hot drink. If you're ready early, the 8:45 bus reaches the lake at 9:30 and gives you 20 more minutes there.", "東武日光駅", "go"),
    ("09:05", "Tobu-Nikko 9:05 → Chuzenji Onsen 9:50", "東武バス 湯元温泉行 東武日光駅→中禅寺温泉", "Take the Tobu Bus bound for Yumoto Onsen up the Irohazaka hairpins, and get off at 中禅寺温泉.", d("nikko", "chuzenji", "transit"), "go"),
    ("09:50", "Lake Chuzenji shore", "中禅寺湖", "Free. Walk west along the water for about 10 minutes, with Mt. Nantai (男体山) rising on your right. Toki Coffee, on the way, is listed as open from 8:00 on Mondays if you need to warm up. The boats don't run in winter.", "中禅寺湖", "see"),
    ("10:15", "Lakefront Observation Terrace", "湖畔展望テラス", "Free, with the lake on one side and Mt. Nantai on the other. Stay about 30 minutes. If you'd rather have the mountain across the water, that view is from Utagahama (歌ヶ浜) on the east shore, about 20 minutes' walk from the bus stop the other way. There's time for one of the two. Expect it to be a few degrees below zero with some wind, so wear everything you brought.", "https://www.google.com/maps/search/?api=1&query=36.7405384,139.4926659&query_place_id=ChIJJ8zqYgCpH2ARxg3SJY55mR0", "see"),
    ("10:45", "Terrace 10:45 → Chuzenji Onsen stop 10:55", "湖畔展望テラス→中禅寺温泉バス停", "Back along the shore to the bus stop.", d("terrace", "chuzenji"), "go"),
    ("11:00", "Chuzenji Onsen 11:00 → Shinkyo 11:29", "東武バス 中禅寺温泉→神橋", "Covered by the pass. If you miss it, the 11:20 reaches Shinkyo at 11:49.", d("chuzenji", "shinkyo", "transit"), "go"),
    ("11:30", "Shinkyo 11:30 → Edokko 11:35", "神橋→江戸っ子", "A short walk down the main street.", d("shinkyo", "edokko"), "go"),
    ("11:35", "Soba and yuba lunch at Edokko", "江戸っ子", "You arrive before the noon rush. It's a small soba shop with a soba and yuba set at about ¥1,500, listed as open on Mondays from 11:00 to 15:00. If it's full or closed, Shinkyouan (神橋庵) by the bridge serves yuba soba every day from 11:00, at about ¥1,600. I couldn't confirm either shop's year-end hours.", "江戸っ子 日光市中鉢石町", "eat"),
    ("12:20", "Edokko 12:20 → Shinkyo 12:25", "江戸っ子→神橋", "Back up the main street.", d("edokko", "shinkyo"), "go"),
    ("12:25", "Shinkyo Bridge", "神橋", "Free from the road bridge beside it, which also has the best view. Walking on it costs ¥300.", "神橋", "see"),
    ("12:40", "Shinkyo 12:40 → Toshogu 12:55", "神橋→表参道→東照宮", "Uphill on the wide cedar approach.", d("shinkyo", "toshogu"), "go"),
    ("12:55", "Toshogu from the outside", "日光東照宮", "Free up to the ticket gate: the big stone torii and the five-storey pagoda. Going inside is ¥1,600 and needs about an hour, so you'd have to skip Takinoo for it.", "日光東照宮", "see"),
    ("13:15", "Toshogu 13:15 → Futarasan 13:20", "上新道→二荒山神社", "Along the path lined with stone lanterns.", d("toshogu", "futarasan"), "go"),
    ("13:20", "Futarasan Shrine", "日光二荒山神社", "The grounds are free. Taiyuin (大猷院) next door is ¥550 if you want one gold-covered interior, but it takes about 40 minutes.", "日光二荒山神社", "see"),
    ("13:35", "Futarasan 13:35 → Takinoo Shrine 14:00", "行者堂→滝尾神社", "The forest path starts beside Futarasan: stone steps up to Gyojado (行者堂), then down the other side. If the steps are icy, turn back and go straight to Kanmangafuchi.", d("futarasan", "takinoo"), "go"),
    ("14:00", "Takinoo Shrine and Shiraito Falls", "滝尾神社・白糸の滝", "Free. A quiet shrine deep in the cedars, with a small waterfall by the entrance and a torii you toss pebbles through for luck.", "滝尾神社 日光", "see"),
    ("14:20", "Takinoo 14:20 → Kanmangafuchi 15:10", "滝尾神社→西参道→慈雲寺→憾満ヶ淵", "About 50 minutes and mostly downhill: back past Futarasan, down the Nishisando approach, across the river and in through the Jiunji temple gate.", d("takinoo", "kanman"), "go"),
    ("15:10", "Kanmangafuchi Abyss", "憾満ヶ淵・化け地蔵", "Free and always open. About 70 stone Jizo in red hats line the path above a lava-rock gorge. You have 40 minutes here, walking one way from the Jiunji gate toward Dainichi bridge. Sunset is 16:32.", "憾満ヶ淵", "see"),
    ("15:50", "Kanmangafuchi 15:50 → Tamozawa bus stop 16:05", "大日橋→田母沢御用邸記念公園", "Carry on along the river path and cross at Dainichi bridge (大日橋).", d("kanman", "tamozawa"), "go"),
    ("16:06", "Tamozawa about 16:06 → Tobu-Nikko 16:16", "東武バス 田母沢御用邸記念公園→東武日光駅", "Covered by the pass. The next one is 10 minutes later and arrives at 16:26. The timetable prints times only for the stop after this one, so be here by 16:05.", d("tamozawa", "nikko", "transit"), "go"),
    ("16:30", "Yuba dinner near the station", "湯波こまち", "About 5 minutes from the station and listed as open until 19:30, so there's no rush. Backup: Junia, a retro cafe a minute from the station, listed until 21:00, cash only. Be back at the station by 18:25.", "湯波こまち 東武日光", "eat"),
]
L = {"08:25": ("ticket", "", "¥2,300"), "09:05": ("bus", "45 min", "In pass"), "10:45": ("walk", "about 10 min", "Free"), "11:00": ("bus", "29 min", "In pass"),
     "11:30": ("walk", "about 5 min", "Free"), "12:20": ("walk", "about 5 min", "Free"), "12:40": ("walk", "about 15 min, uphill", "Free"),
     "13:15": ("walk", "about 5 min", "Free"), "13:35": ("walk", "about 25 min, some steps", "Free"), "14:20": ("walk", "about 50 min", "Free"),
     "15:50": ("walk", "about 15 min", "Free"), "16:06": ("bus", "about 10 min", "In pass")}
# First photo is the large one, the rest go in the grid under it.
SHOTS = {
    "09:50": ["nk_lake_feb", "nk_lake_pano", "nk_lake_shore", "lake_chuzenji", "nk_nantai_dec"],
    "10:15": ["nk_terrace2", "nk_terrace1"],
    "11:35": ["soba", "yuba"],
    "12:25": ["nk_shinkyo_jan24", "nk_shinkyo_jan09", "nk_shinkyo_river", "nk_shinkyo_snow"],
    "12:55": ["nk_pagoda_dec", "nk_torii_out", "nk_torii_pagoda"],
    "13:20": ["nk_futarasan_dec", "nk_forest_dec", "nk_futarasan_torii", "futarasan"],
    "14:00": ["nk_takinoo_gate", "nk_takinoo_jan", "nk_takinoo_luck", "nk_takinoo_falls", "nk_takinoo_cedars"],
    "15:10": ["kanman_jizo", "nk_kan_bake", "nk_kan_autumn", "nk_kan_river", "nk_kan_small", "nk_kan_river2", "nk_kan_hut"],
    "16:30": ["yuba2"],
}
TIPS = {
    "09:50": "The morning sun is behind you when you face Mt. Nantai, so it should be well lit. Try 24 to 35 mm at f/8 with the shore in the foreground. Keep the spare battery in an inside pocket, because the cold drains it.",
    "10:15": "The lake side faces the morning sun, so shade the lens and shoot wide. Then turn around for Mt. Nantai at about 70 mm. Put the camera in its bag before you step into a warm cafe or bus, so the lens doesn't fog.",
    "12:25": "Shoot from the road bridge at about 50 to 85 mm. Rest on the railing and try 1/4 second for smooth water.",
    "12:55": "Hold the camera upright for the pagoda. Expose for the bright sky and lift the shadows later, which a7 III raw files handle well.",
    "13:20": "The red paint stands out against the dark cedars. Drop the exposure by about 2/3 of a stop so the red doesn't wash out.",
    "14:00": "It's dark under the trees even at midday. Open the lens wide and let ISO go to 3200. For the waterfall, brace on a post and try 1/4 second.",
    "15:10": "Stand close to the first Jizo and shoot down the row at 85 mm or longer, f/2 to f/2.8, with a single focus point on the nearest face. Expect shade by this hour, so set the minimum shutter speed to 1/125.",
}


def apply(trips, stop_map, legs):
    for key, src in (("nikko_kanman", "kanman_jizo"), ("nikko_pano", "nk_lake_pano")):
        big = dict(PH[src])
        big["src"] = big["src"].replace("/500px-", "/960px-")
        IMG[key] = big
    t = next(x for x in trips if x["slug"] == "nikko")
    tl = {s[0]: s for s in t["timeline"]}
    t["timeline"] = [tl["05:39"], tl["06:30"]] + STEPS + [tl["18:41"], tl["20:40"]]
    keep = {k: legs[("nikko", k)] for k in ("05:39", "06:30", "18:41", "20:40")}
    for k in [k for k in legs if k[0] == "nikko"]:
        del legs[k]
    for k, v in {**keep, **L}.items():
        legs[("nikko", k)] = v
    stop_map["nikko"] = {k: v[0] for k, v in SHOTS.items()}
    t["shots"], t["phototips"] = SHOTS, TIPS
    FOOD["nikko"] = ["soba", "yuba", "coffee", "yuba2", "katsucurry"]
    t["highlights"] = ["Lake Chuzenji", "Shrines in the cedars", "Kanmangafuchi"]
    t["plans"] = [dict(title="If you're tired, cold or running late", steps=[
        ("", "Tired after lunch", "Skip Takinoo. From Futarasan it's about 25 minutes straight to Kanmangafuchi, so you'd be there around 14:00 with better light."),
        ("", "The bus down is late", "Skip Takinoo as well. Kanmangafuchi stays in the plan either way."),
        ("", "Snow or strong wind at the lake", "Go to the terrace, take your photos and catch the 10:30 bus down instead. It reaches Shinkyo at 10:59."),
        ("", "Extra time near the station", "The next buses after 16:16 get in at 16:26 and 17:06, so you can stay at Kanmangafuchi until dark and still make dinner."),
    ])]
    t["page_hero"] = "nikko_kanman"
    t["gallery"] = ["nikko_pano", "nikko_yomeimon"]
    t["tagline"] = "Lake Chuzenji in the morning, then shrines, cedar forest and the Jizo of Kanmangafuchi on foot. Every stop is free."
    t["budget"] = "about ¥10,000"
    t["backup"] = "None, trains are booked"
    t["checked"] = "Dec 27, 2026"
    t["why_title"] = "How the day works"
    t["why"] = ("The lake comes first, while the sun is on Mt. Nantai. One bus brings you down to town, and the rest is on foot, ending with 40 minutes at Kanmangafuchi. "
                "Apart from food, the ¥2,300 bus pass is the only thing you pay for in Nikko.")
    t["budget_lines"] = [
        ("Metro from Myogadani to Asakusa and back", "¥928"),
        ("Tobu base fare, Asakusa to Tobu-Nikko and back", "¥2,800"),
        ("Chuzenji Onsen free pass, all buses", "¥2,300"),
        ("Lunch, dinner and a coffee (estimate)", "about ¥4,000"),
        ("Already paid, not in the total: express seats both ways", "¥3,700"),
        ("Optional: Taiyuin", "¥550"),
        ("Optional: inside Toshogu", "¥1,600"),
    ]
    t["sights"] = [
        ("Lake Chuzenji and the observation terrace", "Always open", "Free"), ("Shinkyo Bridge", "Daytime", "Free to view, ¥300 to cross"),
        ("Futarasan Shrine grounds", "Daytime", "Free (inner garden is paid)"), ("Takinoo Shrine and Shiraito Falls", "Always open", "Free"),
        ("Kanmangafuchi Abyss", "Always open", "Free"), ("Taiyuin (optional)", "8:00 to 16:00, last entry 15:30", "¥550"),
        ("Inside Nikko Toshogu (optional)", "9:00 to 16:00, last entry 15:30", "¥1,600"),
    ]
    t["food"] = [
        ("Edokko", "江戸っ子", "5 min from Shinkyo", "Soba and yuba set at about ¥1,500.", "Listed as 11:00 to 15:00, closed Wed", "江戸っ子 日光市中鉢石町"),
        ("Shinkyouan", "神橋庵", "By Shinkyo bridge", "Cold yuba soba at about ¥1,600. Cash only.", "11:00 to 16:30, irregular closing days", "神橋庵 日光"),
        ("Toki Coffee", "TOKI COFFEE", "Lake Chuzenji, on the way to the terrace", "Coffee and cheesecake by the lake.", "Listed as 8:00 to 15:00, closed Tue and Wed", "TOKI COFFEE 中禅寺湖"),
        ("Yuba Komachi", "湯波こまち", "5 min from Tobu-Nikko station", "Yuba set meals and yuba tomato ramen.", "Listed as 13:00 to 19:30", "湯波こまち 東武日光"),
        ("Junia", "ジュニア", "1 min from Tobu-Nikko station", "Retro coffee shop with simple meals. Cash only.", "Listed as 9:00 to 21:00", "Junia cafe 日光市松原町"),
    ]
    t["watch"] = [
        "Your trains are fixed: 6:30 out and 18:41 back. Be at Tobu-Nikko station by about 18:25.",
        "Leave Myogadani on the 5:39. The 5:52 is the last one that works and leaves only about 14 min at Asakusa.",
        "Bus times are from Tobu's winter timetable. Tobu runs its normal weekday schedule in Nikko on Dec 28, but warns that buses can run very late when roads are busy.",
        "Shaded steps can freeze, above all on the way to Takinoo. I found no report from this week on ice in town.",
        "Bring cash. Several of the restaurants don't take cards.",
        "Many photos here were taken in snow. I couldn't confirm snow at the lake tomorrow, and I'd expect little or none in town.",
        "Walking times are estimates. You'll walk about 7 to 8 km in all.",
    ]
    t["weather"] = ("Forecast read Dec 27: clear, no rain or snow. In town it's −4°C at dawn and about 6 to 8°C in the afternoon. At the lake it's colder, with some wind. "
                    "Bring thermal layers, gloves you can work the camera in, a hat, long socks and your waterproof hiking shoes.")
