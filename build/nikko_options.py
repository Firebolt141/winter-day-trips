# -*- coding: utf-8 -*-
# Dec 27 2026: Nikko redone after "every single place needs me to pay". Two options side by side, both on the booked Tobu trains.
from data import IMG
from stops import PH

P = dict(nikko="36.7478955,139.6194787", tamozawa="36.7512,139.5915", kanman="36.7491745,139.5895987", maruhide="36.7546142,139.5965357",
         futarasan="36.7584491,139.5964386", takinoo="36.7654404,139.5919455", kaizando="36.7597008,139.5992172", toshogu="36.7580,139.5989",
         komachi="36.7475145,139.6178697", akanuma="36.7695121,139.4531999", yudaki="36.795418,139.428549", resthouse="36.8039129,139.4238286")


def d(a, b, mode="walking"):
    return f"https://www.google.com/maps/dir/?api=1&origin={P[a]}&destination={P[b]}&travelmode={mode}"


FREE = [
    ("08:25", "Arrive at Tobu-Nikko and warm up", "東武日光駅", "You have 40 minutes for a toilet stop and a hot drink. It's about −1°C at this hour. The 8:45 bus works too if you'd rather start early.", "東武日光駅", "go"),
    ("09:05", "Tobu-Nikko 9:05 → Tamozawa about 9:12", "東武バス 日光田母沢御用邸記念公園", "Tobu Bus bound for Yumoto Onsen. ¥350, IC card OK. Get off at 日光田母沢御用邸記念公園.", d("nikko", "tamozawa", "transit"), "go"),
    ("09:12", "Tamozawa 9:12 → Kanmangafuchi 9:25", "大日橋→憾満ヶ淵", "Cross the river at Dainichi bridge (大日橋) and follow the riverside path downstream (time is an estimate).", d("tamozawa", "kanman"), "go"),
    ("09:25", "Kanmangafuchi Abyss", "憾満ヶ淵・化け地蔵", "Free and always open. A lava-rock river gorge with a long row of about 70 stone Jizo in red hats. You walk it one way, so there's no backtracking.", "憾満ヶ淵", "see"),
    ("10:20", "Kanmangafuchi 10:20 → Maruhide Shokudo 10:50", "慈雲寺→安川町", "Leave by the Jiunji temple gate and walk along the river into the Yasukawacho side streets (time is an estimate).", d("kanman", "maruhide"), "go"),
    ("11:00", "Early yuba lunch at Maruhide", "日光まるひで食堂 本店", "Yuba rice bowl or yuba tomato ramen ¥1,200. Cash only. Be there when it opens at 11:00, because its site says Dec 28 is fully booked from 12:00 to 14:00. If it's full, Sanpei Shokudo's handmade soba is nearby.", "日光まるひで食堂 本店", "eat"),
    ("11:50", "Maruhide 11:50 → Futarasan Shrine 12:00", "西参道→二荒山神社", "A short walk up the Nishisando approach under tall cedars.", d("maruhide", "futarasan"), "go"),
    ("12:00", "Futarasan Shrine, with Taiyuin optional", "日光二荒山神社・大猷院", "Futarasan's grounds are free. Taiyuin next door is ¥550 and takes about 40 minutes (winter hours 8:00 to 16:00, last entry 15:30). If you pay for one thing today, I'd choose Taiyuin.", "日光二荒山神社", "see"),
    ("13:05", "Futarasan 13:05 → Takinoo Shrine 13:30", "行者堂→滝尾神社", "The forest path starts beside the Futarasan torii: stone steps up to Gyojado (行者堂), then down the other side. Shaded steps can freeze. If they're icy, skip this loop and go straight to Toshogu.", d("futarasan", "takinoo"), "go"),
    ("13:30", "Takinoo Shrine and Shiraito Falls", "滝尾神社・白糸の滝", "Free. A quiet shrine deep in the cedars, with a small waterfall by the entrance and a torii you toss pebbles through for luck.", "滝尾神社 日光", "see"),
    ("14:05", "Takinoo 14:05 → Toshogu 14:40", "滝尾古道→開山堂→東照宮", "Down the old stone-paved path, past Kaizando hall (開山堂), to the front of Toshogu. All free.", d("takinoo", "toshogu"), "go"),
    ("14:40", "Toshogu, free outside, optional inside", "日光東照宮", "The five-storey pagoda and the big stone torii are outside the ticket gate, so they're free to see. Going in to the Yomeimon and the three monkeys is ¥1,600: closes 16:00, last entry 15:30.", "日光東照宮", "see"),
    ("15:50", "Toshogu 15:50 → Yuba Komachi 16:35", "神橋→東武日光駅前", "Down past the red Shinkyo bridge (free to look at, ¥300 to walk on) and along the old main street. Sunset is 16:32. If you skip the inside of Toshogu, you're here an hour earlier.", d("toshogu", "komachi"), "go"),
    ("16:35", "Warm dinner near the station", "湯波こまち", "Yuba set meals inside Hotel Viva Nikko, about 5 minutes from the station and listed on Google as open until 19:30. Backup: Junia, a retro cafe a minute from the station, listed until 21:00, cash only.", "湯波こまち 東武日光", "eat"),
]
SNOW = [
    ("08:25", "Buy the Yumoto Onsen free pass", "湯元温泉フリーパス", "¥3,500 at the tourist center in Tobu-Nikko station, which opens at 8:20. Use the station toilet too, as toilets are scarce on the marsh. Carry water and snacks from Tokyo.", "東武日光駅", "go"),
    ("08:45", "Tobu-Nikko 8:45 → Akanuma 9:49", "東武バス 湯元温泉行 赤沼", "Tobu Bus bound for Yumoto Onsen. If you miss it, the 9:05 reaches Akanuma at 10:09.", d("nikko", "akanuma", "transit"), "go"),
    ("10:00", "Senjogahara snow walk", "戦場ヶ原 赤沼→青木橋→泉門池→湯滝", "About 5 km, 2.5 to 3 hours, nearly flat. The visitor center measured 10 to 15 cm of snow on Dec 23, slippery where trodden, and advises waterproof boots with chain spikes. Put the spikes on at Akanuma. If you aren't at Izumiyado pond (泉門池) by about 12:15, plan on the 14:01 bus from Yudaki-iriguchi instead of the 13:31.", d("akanuma", "yudaki"), "see"),
    ("13:00", "Yudaki Falls", "湯滝", "Free. A 70 m fall you see from close up at the bottom. The car park and its toilets are shut for winter. Then about 10 minutes up to the bus stop.", "湯滝 日光", "see"),
    ("13:31", "Yudaki-iriguchi 13:31 → Yumoto Onsen 13:40", "湯滝入口→湯元温泉", "Next bus about 14:01. Covered by the pass.", d("yudaki", "resthouse", "transit"), "go"),
    ("13:45", "Late lunch at Yumoto Rest House", "日光湯元レストハウス", "Curry, udon and noodles looking over Lake Yunoko. Google lists 11:00 to 15:00, cash only, but I couldn't confirm it opens on Dec 28, so carry food.", "日光湯元レストハウス", "eat"),
    ("14:30", "Hot spring bath (optional)", "奥日光小西ホテル 日帰り入浴", "¥1,100 with your own towel, ¥1,400 with a rental one, cash only. Day bathing runs 13:00 to 21:00 in winter, but phone first as some days are closed to visitors. Or walk around the steaming springs behind the village for free.", "奥日光小西ホテル", "see"),
    ("15:50", "Yumoto Onsen 15:50 → Tobu-Nikko 17:06", "湯元温泉→東武日光駅", "This leaves 95 minutes before your train in case of delays. The 15:10 (arrives 16:26) is safer if snow falls. The last one worth taking is the 16:03 (arrives 17:11).", d("resthouse", "nikko", "transit"), "go"),
    ("17:15", "Warm dinner near the station", "湯波こまち", "Yuba set meals about 5 minutes from the station, listed on Google as open until 19:30.", "湯波こまち 東武日光", "eat"),
]
L_FREE = {"08:25": ("walk", "40 min to spare", "Free"), "09:05": ("bus", "about 7 min", "¥350"), "09:12": ("walk", "about 13 min", "Free"),
          "10:20": ("walk", "about 30 min", "Free"), "11:50": ("walk", "about 10 min", "Free"), "13:05": ("walk", "about 25 min, some steps", "Free"),
          "14:05": ("walk", "about 35 min", "Free"), "15:50": ("walk", "about 45 min, downhill", "Free")}
L_SNOW = {"08:25": ("ticket", "", "¥3,500"), "08:45": ("bus", "1h04", "In pass"), "13:31": ("bus", "9 min", "In pass"), "15:50": ("bus", "1h16", "In pass")}
S_FREE = {"09:25": "kanman_jizo", "11:00": "yuba", "12:00": "futarasan", "13:30": "takinoo", "14:40": "toshogu_s", "16:35": "yuba2"}
S_SNOW = {"10:00": "senjo_snow", "13:00": "yudaki", "13:45": "katsucurry", "17:15": "yuba2"}


def apply(trips, stop_map, legs):
    big = dict(PH["kanman_jizo"]); big["src"] = big["src"].replace("/500px-", "/960px-")
    IMG["nikko_kanman"] = big
    snow = dict(PH["senjo_snow"]); snow["src"] = snow["src"].replace("/500px-", "/960px-")
    IMG["nikko_senjo"] = snow
    t = next(x for x in trips if x["slug"] == "nikko")
    tl = {s[0]: s for s in t["timeline"]}
    head, tail = [tl["05:39"], tl["06:30"]], [tl["18:41"], tl["20:40"]]
    t["options"] = [
        dict(key="free", open=True, title="1. Free town and forest walk (my pick)", leave="5:39", home="21:04",
             includes="Kanmangafuchi, Futarasan, forest path to Takinoo Shrine, old streets. Taiyuin and Toshogu optional. About 8 km, easy.",
             cost="¥4,078 + food", if15="",
             status="Waterproof hiking shoes are enough. Optional: Taiyuin ¥550, Toshogu ¥1,600.", steps=head + FREE + tail),
        dict(key="snow", open=False, title="2. Senjogahara snow walk", leave="5:39", home="21:04",
             includes="Snow-covered marsh from Akanuma to Yudaki Falls, then Yumoto Onsen. About 5 km, moderate. Needs spikes.",
             cost="¥7,228 + food + spikes", if15="",
             status="Only with chain spikes (チェーンスパイク) over waterproof hiking shoes, plus long socks and gloves. Buy them in Tokyo on Sun Dec 27: I found no rental in Nikko. Montbell's cost ¥4,400 to ¥5,800, and its Tobu Ikebukuro store is open until 19:00 that day (stock not checked).", steps=head + SNOW + tail),
    ]
    t["timeline"] = t["options"][0]["steps"]
    t["plans"] = [dict(title="If it snows, a path is icy or a bus is late", steps=[
        ("", "Fresh snow or strong wind", "Do the free town walk. Buses up the Irohazaka hairpins are the first thing to slow down, and Yumoto is over an hour from your train."),
        ("", "Icy steps to Takinoo", "Go straight from Futarasan to Toshogu, about 5 minutes, and see Kaizando from the front side if you like."),
        ("", "No bus from the station", "Walk to Shinkyo in about 30 minutes, then along the river to Kanmangafuchi in about 25 more."),
        ("", "On the marsh and out of time", "Turn back to Akanuma. Buses to Tobu-Nikko leave there at 13:12, 13:47, 14:07 and 14:37."),
    ])]
    t["page_hero"] = "nikko_kanman"
    t["gallery"] = ["nikko_senjo", "nikko_shinkyo"]
    t["tagline"] = "Two ways to do the day on your booked trains: a mostly free walk past river Jizo and forest shrines, or a snow walk across Senjogahara."
    t["budget"] = "about ¥11,000 or ¥14,000"
    t["backup"] = "None, trains are booked"
    t["checked"] = "Dec 27, 2026"
    t["why"] = ("The old plan charged you at nearly every stop, so this one starts from free places. Of the three you named, Kanmangafuchi is free, "
                "Taiyuin is ¥550 and Toshogu is ¥1,600, so the last two are optional. I'd do the free walk unless you've bought spikes.")
    t["budget_lines"] = [
        ("Metro from Myogadani to Asakusa and back", "¥928"),
        ("Tobu base fare, Asakusa to Tobu-Nikko and back", "¥2,800"),
        ("Limited express seats, already paid", "¥3,700"),
        ("Free walk: one bus ride", "¥350"),
        ("Snow walk: Yumoto Onsen free pass", "¥3,500"),
        ("Snow walk: chain spikes, not in the total", "¥4,400 to ¥5,800"),
        ("Lunch, dinner and a hot drink (estimate)", "about ¥3,000"),
        ("Optional: Taiyuin", "¥550"),
        ("Optional: Toshogu", "¥1,600"),
        ("Optional: Yumoto day bath, own towel", "¥1,100"),
    ]
    t["sights"] = [
        ("Kanmangafuchi Abyss", "Always open", "Free"), ("Takinoo Shrine and Shiraito Falls", "Always open", "Free"),
        ("Futarasan Shrine grounds", "Daytime", "Free (inner garden is paid)"), ("Shinkyo Bridge", "Daytime", "Free to view, ¥300 to cross"),
        ("Taiyuin", "8:00 to 16:00, last entry 15:30", "¥550 (¥1,000 with Sanbutsudo and the treasure house)"),
        ("Nikko Toshogu", "9:00 to 16:00, last entry 15:30", "¥1,600"),
        ("Senjogahara trail and Yudaki Falls", "Always open, snow-covered", "Free"),
    ]
    t["food"] = [
        ("Maruhide Shokudo", "日光まるひで食堂 本店", "Yasukawacho, near the west approach", "Yuba bowls and noodles ¥1,100 to ¥1,250. Cash only.", "11:00 to 16:00. Fully booked 12:00 to 14:00 on Dec 28", "日光まるひで食堂 本店"),
        ("Sanpei Shokudo", "三平食堂", "Yasukawacho", "Handmade soba. Cash only.", "From 11:00, irregular closing days", "三平食堂 日光"),
        ("Yuba Komachi", "湯波こまち", "5 min from Tobu-Nikko station", "Yuba set meals and yuba tomato ramen.", "Listed as 13:00 to 19:30", "湯波こまち 東武日光"),
        ("Junia", "ジュニア", "1 min from Tobu-Nikko station", "Retro coffee shop with simple meals. Cash only.", "Listed as 9:00 to 21:00", "Junia cafe 日光市松原町"),
        ("Yumoto Rest House", "日光湯元レストハウス", "Yumoto Onsen, for the snow walk", "Katsu curry, udon and yuba ramen by the lake. Cash only.", "Listed as 11:00 to 15:00, Dec 28 not confirmed", "日光湯元レストハウス"),
    ]
    t["watch"] = [
        "Your trains are fixed: 6:30 out and 18:41 back. Be at Tobu-Nikko station by about 18:25.",
        "Leave Myogadani on the 5:39. The 5:52 is the last one that works and leaves only about 14 min at Asakusa.",
        "Don't do the marsh without spikes. Waterproof shoes keep you dry but won't hold on packed ice.",
        "Bus times are from Tobu's winter timetable (Dec 1 to Mar 31). Tobu warns that buses can run very late when roads are busy.",
        "Shaded steps in town can freeze in the morning. I found no report from this week on ice in town.",
        "Both visitor centers on the marsh are closed on Monday. Keep away from the monkeys there and don't show food.",
        "The lake cruise in japan-guide's Okunikko course is closed from Dec 1 to mid-April, so the snow walk uses the bus instead.",
        "Walking times are estimates.",
    ]
    t["weather"] = ("Forecast read Dec 27: clear, no rain or snow. Town −4°C at dawn, about 6 to 8°C in the afternoon. The marsh stays between about −4 and 1°C in the daytime with wind of 5 m/s. "
                    "Thermal layers, gloves, hat and long socks. Sunglasses for the snow walk.")
    for key, steps, lg, st in (("free", FREE, L_FREE, S_FREE), ("snow", SNOW, L_SNOW, S_SNOW)):
        sl = "nikko-" + key
        stop_map[sl] = dict(st)
        for tm in ("05:39", "06:30", "18:41", "20:40"):
            legs[(sl, tm)] = legs[("nikko", tm)]
        for tm, v in lg.items():
            legs[(sl, tm)] = v
    # credits page lists photos by trip slug
    stop_map["nikko"] = {**{"a" + k: v for k, v in S_FREE.items()}, **{"b" + k: v for k, v in S_SNOW.items()}}
