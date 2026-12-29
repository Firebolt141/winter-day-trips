# -*- coding: utf-8 -*-
# Mon Jan 4 2027: Nagoya by Shinkansen. Atsuta Shrine, eel lunch, Osu, then Nabana no Sato for its onsen and lights.
# Trains read for this date on Yahoo! Transit on Dec 30 2026 (JST). Buses from Meitetsu Bus and Mie Kotsu.
from data import IMG
import stops
from stops import PH, FOOD, PLACE, _entry
from rides import LINES, RIDES, POINTS, SLUGS, ride
from book import BOOK

S = "nagoya"
LINES.setdefault("SK", ("sq", "#0072ba", "新", "Tokaido Shinkansen"))
LINES.setdefault("NH", ("sq", "#c8102e", "NH", "Meitetsu Nagoya Line"))
LINES.setdefault("NM", ("ring", "#8d6bb0", "M", "Meijo Line"))
LINES.setdefault("NT", ("ring", "#0089c4", "T", "Tsurumai Line"))
LINES.setdefault("NHI", ("ring", "#e0a800", "H", "Higashiyama Line"))

# file: (author, licence, width). Read from the Commons API on Dec 30 2026.
stops.LIC.update({
    "Shinkansen_N700S_series_photographed_at_Higashi-Tagonoura_with_Mount_Fuji_in_the_background,_10_April_2023.jpg": ("Takeshi Aida", "CC BY-SA 2.0", 7366),
    "Atsuta_Shrine.jpg": ("Bariston", "CC BY-SA 4.0", 5938),
    "熱田神宮.jpg": ("相馬次郎師常", "CC BY-SA 4.0", 4000),
    "熱田神宮_-_panoramio.jpg": ("Roman SUZUKI", "CC BY 3.0", 2592),
    "熱田神宮_-_panoramio_(1).jpg": ("Roman SUZUKI", "CC BY 3.0", 2592),
    "熱田神宮_-_panoramio_(3).jpg": ("くろふね", "CC BY 3.0", 5184),
    "熱田神宮_-_panoramio_(5).jpg": ("くろふね", "CC BY 3.0", 5184),
    "Miya_kishimen_by_inazakira.jpg": ("inazakira", "CC BY-SA 2.0", 2592),
    "Hitsumabushi_(22669421028).jpg": ("Jun Seita", "CC BY 2.0", 2447),
    "Hitsumabushi1.jpg": ("Kanesue", "CC BY 2.0", 4032),
    "Hitsumabushi_2.JPG": ("Banku", "CC BY-SA 3.0", 2048),
    "Ōsu_Kannon_(Naka-ku,_Nagoya)_VLux5_hdsr_102.jpg": ("Hyppolyte de Saint-Rambert", "CC BY 4.0", 4251),
    "Ōsu_Kannon_(Naka-ku,_Nagoya)_VLux5_hdsr_d03.jpg": ("Hyppolyte de Saint-Rambert", "CC BY 4.0", 4864),
    "Ōsu_Kannon_(Naka-ku,_Nagoya)_VLux5_hdsr_p04.jpg": ("Hyppolyte de Saint-Rambert", "CC BY 4.0", 4864),
    "大須商店街IMG_20220316_161800_03.jpg": ("経済特区", "CC BY-SA 4.0", 3840),
    "大須商店街の門松IMG_20220107_HDR_01.jpg": ("経済特区", "CC BY-SA 4.0", 2160),
    "大須_万松寺通り_(52208005883).jpg": ("m-louis .®", "CC BY-SA 2.0", 8017),
    "Mitarashi_dango_001.jpg": ("Ocdp", "CC0", 4288),
    "CodazziUiro1.jpg": ("小太刀", "CC BY-SA 3.0", 650),
    "Tenmusu_Senju_Kita_20161107.jpg": ("円周率３パーセント", "CC BY-SA 4.0", 5472),
    "Nabana_no_Sato_Illumination.jpg": ("Hustvedt", "CC BY-SA 3.0", 3008),
    "Nabana_no_Sato_Chapel_Illumination.jpg": ("Hustvedt", "CC BY-SA 3.0", 3008),
    "Nabana_no_Sato_Island_Fuji_Illumination.jpg": ("Hustvedt", "CC BY-SA 3.0", 1769),
    "Nabana_no_Sato_Tunnel_Of_Light,_Nagoya,_Japan,_11-06-2025.jpg": ("Leongyy02", "CC BY 4.0", 4096),
    "View_of_Nabana-no-sato,_Nagoya,_Japan,_June_2025.jpg": ("Leongyy02", "CC BY-SA 4.0", 4096),
    "Begonia_Garden,_Nabana-no-sato,_Nagoya,_Japan,_June_2025.jpg": ("Leongyy02", "CC BY-SA 4.0", 3264),
    "Reflection_at_nabana_no_sato_2008_(3059665505).jpg": ("Emran Kassim", "CC BY 2.0", 2448),
    "Nabana_no_Sato_(Winter_Illumination),_Kuwana,_Mie,_Japan,_HDR,_panorama,_night_shoot_-_panoramio.jpg": ("carloshonda", "CC BY 3.0", 2048),
    "Ebi_Fry_003.jpg": ("Ocdp", "CC0", 4288),
    "Fried_Shrimp_Kurofunetei.jpg": ("さえぼー", "CC BY-SA 4.0", 4032),
})
PH.update({k: _entry(f, c) for k, (f, c) in {
    "ng_shinkansen": ("Shinkansen_N700S_series_photographed_at_Higashi-Tagonoura_with_Mount_Fuji_in_the_background,_10_April_2023.jpg", "An N700S Shinkansen passing Mt. Fuji, April 2023"),
    "ng_atsuta": ("Atsuta_Shrine.jpg", "Atsuta Shrine, April 2019"),
    "ng_atsuta2": ("熱田神宮.jpg", "Atsuta Shrine, March 2012"),
    "ng_atsuta_jan": ("熱田神宮_-_panoramio.jpg", "Atsuta Shrine, January 2010"),
    "ng_atsuta_jan2": ("熱田神宮_-_panoramio_(1).jpg", "Atsuta Shrine, January 2010"),
    "ng_atsuta_dec": ("熱田神宮_-_panoramio_(3).jpg", "Atsuta Shrine, December 29, 2012"),
    "ng_atsuta_dec2": ("熱田神宮_-_panoramio_(5).jpg", "Atsuta Shrine, December 29, 2012"),
    "ng_kishimen": ("Miya_kishimen_by_inazakira.jpg", "Miya kishimen, January 2011"),
    "ng_hitsu": ("Hitsumabushi_(22669421028).jpg", "Hitsumabushi, November 2015"),
    "ng_hitsu2": ("Hitsumabushi1.jpg", "Hitsumabushi, October 2020"),
    "ng_hitsu3": ("Hitsumabushi_2.JPG", "Hitsumabushi, May 2010"),
    "ng_osu": ("Ōsu_Kannon_(Naka-ku,_Nagoya)_VLux5_hdsr_102.jpg", "Osu Kannon, May 2025"),
    "ng_osu2": ("Ōsu_Kannon_(Naka-ku,_Nagoya)_VLux5_hdsr_d03.jpg", "Osu Kannon, April 2025"),
    "ng_osu3": ("Ōsu_Kannon_(Naka-ku,_Nagoya)_VLux5_hdsr_p04.jpg", "Osu Kannon, April 2025"),
    "ng_arcade": ("大須商店街IMG_20220316_161800_03.jpg", "Osu shopping street, March 2022"),
    "ng_arcade_ny": ("大須商店街の門松IMG_20220107_HDR_01.jpg", "New Year pine decorations in the Osu arcade, January 7, 2022"),
    "ng_banshoji": ("大須_万松寺通り_(52208005883).jpg", "Banshoji-dori in the evening, March 2022"),
    "ng_dango": ("Mitarashi_dango_001.jpg", "Mitarashi dango"),
    "ng_uiro": ("CodazziUiro1.jpg", "Uiro, Nagoya's steamed rice cake"),
    "ng_tenmusu": ("Tenmusu_Senju_Kita_20161107.jpg", "Tenmusu, rice balls with a prawn tempura inside, November 2016"),
    "ng_lights": ("Nabana_no_Sato_Illumination.jpg", "Nabana no Sato's lights in an earlier season"),
    "ng_chapel": ("Nabana_no_Sato_Chapel_Illumination.jpg", "The chapel and its lit trees in an earlier season"),
    "ng_fuji": ("Nabana_no_Sato_Island_Fuji_Illumination.jpg", "The Island Fuji viewing ride at night, in an earlier season"),
    "ng_tunnel": ("Nabana_no_Sato_Tunnel_Of_Light,_Nagoya,_Japan,_11-06-2025.jpg", "Inside the tunnel of light, June 2025"),
    "ng_park": ("View_of_Nabana-no-sato,_Nagoya,_Japan,_June_2025.jpg", "Nabana no Sato at dusk, June 2025"),
    "ng_begonia": ("Begonia_Garden,_Nabana-no-sato,_Nagoya,_Japan,_June_2025.jpg", "The Begonia Garden, June 2025"),
    "ng_reflect": ("Reflection_at_nabana_no_sato_2008_(3059665505).jpg", "Lights mirrored in the water, November 2008"),
    "ng_bath": ("Yakushi-yu_open-air_bath_01.jpg", "An outdoor rock bath in another onsen town. Not a photo of Sato no Yu"),
    "ng_ebi": ("Ebi_Fry_003.jpg", "Ebi fry, breaded fried prawns"),
    "ng_ebi2": ("Fried_Shrimp_Kurofunetei.jpg", "Fried prawns with tartar sauce, August 2023"),
}.items()})
PLACE.update({"ng_kishimen_area"})


def place(q, pid):
    return f"https://www.google.com/maps/search/?api=1&query={q}&query_place_id={pid}"


def go(a, b, mode="walking"):
    return f"https://www.google.com/maps/dir/?api=1&origin={a}&destination={b}&travelmode={mode}"


HORAI, HONGU, KISHI = "35.12227,136.9085645", "35.1266916,136.9086904", "35.1246599,136.908491"
UIRO, DANGO, SATO, MARU, MBC = "35.1590243,136.9003089", "35.158633,136.901357", "35.0806813,136.7043514", "35.1694466,136.8829714", "35.1683722,136.8843556"
HORAI_L = place(HORAI, "ChIJAQBwxBh6A2ARcxKia4ZEwwI")

STEPS = [
    ("07:50", "Myogadani 7:50 → Tokyo 8:03", "茗荷谷→東京", "", "東京駅", "go"),
    ("08:21", "Tokyo 8:21 → Nagoya 9:56", "東京→名古屋", "", "名古屋駅", "go"),
    ("10:10", "Meitetsu Nagoya 10:10 → Jingu-mae 10:17", "名鉄名古屋→神宮前", "", "神宮前駅", "go"),
    ("10:17", "Jingu-mae 10:17 → Atsuta Horaiken 10:25", "神宮前駅→あつた蓬莱軒 神宮店", "", go("神宮前駅", HORAI), "go"),
    ("10:25", "Put your name down for lunch", "あつた蓬莱軒 神宮店", "", HORAI_L, "tip"),
    ("10:35", "Atsuta Shrine", "熱田神宮", "", place(HONGU, "ChIJh1WR02B7A2ARLkpep5s6axw"), "see"),
    ("11:15", "Share a bowl of kishimen in the shrine", "宮きしめん 神宮店", "", place(KISHI, "ChIJ-c22cxl6A2ARx4gE5g3fNxI"), "eat"),
    ("11:50", "Hitsumabushi at Atsuta Horaiken", "ひつまぶし あつた蓬莱軒 神宮店", "", HORAI_L, "eat"),
    ("12:45", "Horaiken 12:45 → Atsuta Jingu Temma-cho station 12:52", "あつた蓬莱軒→熱田神宮伝馬町駅", "", go(HORAI, "熱田神宮伝馬町駅"), "go"),
    ("12:55", "Atsuta Jingu Temma-cho 12:55 → Kamimaezu 13:04", "熱田神宮伝馬町→上前津", "", "上前津駅", "go"),
    ("13:10", "Osu arcades and the puppet clock", "大須商店街・万松寺", "", "大須商店街 名古屋", "see"),
    ("14:05", "Osu snacks, one or two", "新雀本店・大須ういろ", "", place(DANGO, "ChIJq_E2bzN3A2ARjVVmwTeMh5E"), "eat"),
    ("14:20", "Osu Kannon", "大須観音", "", "大須観音 名古屋", "see"),
    ("14:43", "Osu Kannon 14:43 → Nagoya 14:55", "大須観音→伏見→名古屋", "", "名古屋駅", "go"),
    ("15:20", "Meitetsu Bus Center 15:20 → Nabana no Sato 15:55", "名鉄バスセンター→なばなの里", "", "なばなの里", "go"),
    ("16:00", "Soak at Sato no Yu", "なばなの里 里の湯", "", place(SATO, "ChIJ-3atO_maA2ARA8TUvClfW3g"), "see"),
    ("17:00", "Nabana no Sato lights", "なばなの里 イルミネーション", "", "なばなの里", "see"),
    ("18:35", "Nabana no Sato 18:35 → Meitetsu Bus Center 19:15", "なばなの里→名鉄バスセンター", "", place(MBC, "ChIJE14oCt52A2ARapZgCk-A75o"), "go"),
    ("19:25", "Giant fried prawns at Maruha Shokudo", "まるは食堂 JR名古屋駅店", "", place(MARU, "ChIJAanjZOd2A2ARGVmLD2Rf8j0"), "eat"),
    ("20:33", "Nagoya 20:33 → Tokyo 22:09", "名古屋→東京", "", "東京駅", "go"),
    ("22:21", "Tokyo 22:21 → Myogadani 22:33", "東京→茗荷谷", "", "茗荷谷駅", "go"),
]
L = {"07:50": ("train", "13 min, no change", "¥178"), "08:21": ("train", "1h35", "¥11,500 reserved"), "10:10": ("train", "7 min, no change", "¥250"),
     "10:17": ("walk", "about 8 min", "Free"), "12:45": ("walk", "about 7 min", "Free"), "12:55": ("train", "9 min, no change", "¥240"),
     "14:43": ("train", "12 min, one change", "¥210"), "15:20": ("bus", "35 min", "¥1,300"), "18:35": ("bus", "about 40 min", "¥1,300"),
     "20:33": ("train", "1h36", "¥11,500 reserved"), "22:21": ("train", "12 min, no change", "¥178")}

MYO, TYO, NGO = ("Myogadani", "茗荷谷"), ("Tokyo", "東京"), ("Nagoya", "名古屋")
OSK, FUS = ("Osu Kannon", "大須観音"), ("Fushimi", "伏見")
BC, NAB = ("Meitetsu Bus Center", "名鉄バスセンター"), ("Nabana no Sato", "なばなの里")


def mp(r, o, d):
    r["map"] = f"https://www.google.com/maps/dir/?api=1&origin={o}&destination={d}&travelmode=transit"
    return r


SLUGS.add(S)
RIDES.update({
    (S, "07:50"): [ride("M", "7:50", MYO, TYO, "8:03", ("Honancho-bound", "方南町行"), "Platform 1", "23", "Six stops.")],
    (S, "08:21"): [ride("SK", "8:21", TYO, NGO, "9:56", ("Hakata-bound", "博多行"), "Platform 19", "", "Arrives on platform 17.", "Nozomi 127 のぞみ127号")],
    (S, "10:10"): [ride("NH", "10:10", ("Meitetsu Nagoya", "名鉄名古屋"), ("Jingu-mae", "神宮前"), "10:17", ("Kowa-bound", "河和行"), "Platform 4", "", "Limited express (特急). Arrives on platform 3.")],
    (S, "12:55"): [ride("NM", "12:55", ("Atsuta Jingu Temma-cho", "熱田神宮伝馬町"), ("Kamimaezu", "上前津"), "13:04", ("Clockwise, for Kanayama and Sakae", "右回り 金山・栄方面"), "Platform 2", "", "Five stops.")],
    (S, "14:43"): [
        ride("NT", "14:43", OSK, FUS, "14:44", ("Kami-Otai-bound", "上小田井行"), "Platform 2", "", "One stop. Then 8 min to change."),
        ride("NHI", "14:52", FUS, NGO, "14:55", ("Takabata-bound", "高畑行"), "Platform 2"),
    ],
    (S, "15:20"): [mp(ride("BUS", "15:20", BC, NAB, "15:55", ("Nabana no Sato, Nagashima Onsen", "なばなの里・長島温泉方面"), "4F, stop 22", "", "No bookings and no standing. Tap Suica when you board.", "Meitetsu Bus and Mie Kotsu"), MBC, "なばなの里")],
    (S, "18:35"): [mp(ride("BUS", "18:35", NAB, BC, "19:15", ("Nagoya, Meitetsu Bus Center", "名古屋 名鉄バスセンター行"), "Stop 1", "", "", "Meitetsu Bus and Mie Kotsu"), "なばなの里", MBC)],
    (S, "20:33"): [ride("SK", "20:33", NGO, TYO, "22:09", ("Tokyo-bound", "東京行"), "Platform 15", "", "Arrives on platform 18.", "Nozomi 494 のぞみ494号")],
    (S, "22:21"): [ride("M", "22:21", TYO, MYO, "22:33", ("Ikebukuro-bound", "池袋行"), "Platform 2", "17", "Six stops.")],
})
POINTS.update({(S, k): v for k, v in {
    "07:50": ["Gives you 18 minutes at Tokyo to reach the Shinkansen and buy a coffee.",
              ("Meeting up", "By the Shinkansen gates at Tokyo at 8:10, or in your seats.")],
    "08:21": ["Mt. Fuji is on the right, about 45 minutes in. Seats D and E are on that side.",
              ("Reserved only", "Every Nozomi is all-reserved until Jan 5, so you need seats before you board."),
              ("Nearby trains", "8:12 gets in at 9:48, and 8:30 at 10:09.")],
    "10:10": ["Follow the signs for Meitetsu (名鉄). It's a separate station next door, about 8 minutes on foot.",
              "Trains run every few minutes, so any one that stops at Jingu-mae is fine."],
    "10:17": ["Head south beside the shrine to the south gate (南門)."],
    "10:25": [("Do", "Give your name and group size at the counter, and ask how long the wait is."),
              ("Why now", "It's the famous one and takes no bookings for this dish. Your wait is then spent in the shrine across the road."),
              ("Counter not open yet?", "Doors open at 11:00 and names are taken some time before. Queue for a few minutes, or come back by 10:45."),
              ("Open", "11:00 to 19:00 last order on Jan 4, from its own New Year calendar.")],
    "10:35": [("Free", "The grounds are open all day."),
              ("See", "The main hall at the end of the forest path, the 1,000-year-old camphor tree (大楠), and Nobunaga's wall (信長塀)."),
              ("New Year", "Still first-visit season, so expect people. Food stalls usually stay until about Jan 5, but this year's dates aren't confirmed."),
              ("Extra", "Kusanagi Hall of swords (草薙館), ¥500, 9:00 to 16:30.")],
    "11:15": [("Eat", "Flat, wide Nagoya noodles in a clear bonito broth, eaten outside among the trees."),
              ("Cost", "About ¥850 for the plain hot bowl. Share one, because lunch is big."),
              ("Open", "9:00 to 17:30 on Jan 4, with a short menu and cash only."),
              ("Skip it", "If your table comes up early.")],
    "11:50": [("Eat", "Charcoal-grilled eel over rice, eaten three ways: plain, with wasabi and spring onion, then with broth poured over."),
              ("Cost", "¥4,950. The 1.5 size is ¥6,600."),
              ("Time", "This is a guess. You sit down when they call you."),
              ("Not into eel?", "Tempura set from ¥3,100 and sashimi set from ¥3,600."),
              ("Wait too long?", "If they say more than 90 minutes, have a full kishimen in the shrine and go to Osu early.")],
    "12:55": ["No change. Get off at Kamimaezu, a few minutes from the Osu arcades."],
    "13:10": [("See", "Covered arcades with old shops, used clothes, games and street food."),
              ("At 14:00", "Banshoji temple's mechanical Nobunaga puppets perform. Free, and it can be cancelled in bad weather."),
              ("Open", "Each shop sets its own days. Many are back to normal hours by Jan 4.")],
    "14:05": [("Shinsuzume", "Mitarashi and kinako dango, about ¥100 a stick, from 12:00. Cash only. Jan 4 not confirmed."),
              ("Osu Uiro", "Bite-size uiro, five for ¥550 plus tax. Open 10:00 to 18:00 on Jan 4, confirmed."),
              ("Senju", "Tenmusu, five for about ¥970, until 18:00. Jan 4 not confirmed.")],
    "14:20": [("Free", "The big red temple at the west end of the arcades."), "The subway entrance is right beside it."],
    "14:43": ["You then have 25 minutes to find the bus.",
              ("Running early", "The 14:40 bus gives you 40 more minutes at Nabana. Leave Osu by 14:05.")],
    "15:20": ["The bus center is on the 4th floor of the Meitetsu building, by Meitetsu Nagoya station.",
              ("If it's full", "The next ones leave at 15:50 and 16:20."),
              ("Tickets", "Buy the Nabana ticket at a 7-Eleven or FamilyMart on the way: ¥3,000 instead of ¥3,200 at the gate.")],
    "16:00": [("Soak", "Nagashima Onsen water from 1,582 m down, 61°C at the source, with outdoor rock baths and a sauna."),
              ("Cost", "¥1,300. Use the ¥1,000 coupon that comes with your park ticket and pay ¥300."),
              ("Bring", "Nothing. Face and bath towels are included."),
              ("Tattoos", "Not allowed, even covered."),
              ("Why now", "It can close its doors early when it gets busy after dark."),
              ("Be out by", "16:55, with dry hair and a warm hat.")],
    "17:00": [("Lights on", "About 17:10, when the chapel bell rings. That's last season's early-January time, and sunset is 16:54."),
              ("See", "The 200 m tunnel of light, the river of light, and this year's big show, Wild Paradise (野生の楽園), about 10 minutes long."),
              ("Warm up", "The Begonia Garden greenhouse is in your ticket."),
              ("Soba", "Bashoan (芭蕉庵) does prawn kakiage soba for ¥1,900 if you're hungry. Its Jan 4 hours aren't confirmed."),
              ("Optional", "Island Fuji lifts you 45 m above the lights, ¥800, cash only. January hours not posted.")],
    "18:35": ["Be at the stop 10 minutes early, because nobody may stand.",
              ("Next buses", "18:50 gets in at 19:30, and 19:05 at 19:45. Both still leave time for dinner.")],
    "19:25": [("Eat", "Jumbo ebi fry, Nagoya's favourite seafood. The set with two is about ¥2,300, and one with sashimi is about ¥2,000."),
              ("Where", "Inside JR Nagoya Station, on Umaimon-dori by the Hirokoji exit (広小路口)."),
              ("Open", "Last order 20:30, closes 21:00. Normal hours again from Jan 4."),
              ("Leave by", "20:20.")],
    "20:33": ["If dinner runs late, the 20:50 reaches Tokyo at 22:24 and the 21:06 at 22:42.",
              ("No seat?", "Hikari 664 at 20:31 has unreserved cars, ¥10,560, and arrives at 22:18.")],
    "22:21": ["You have 12 minutes to change."],
}.items()})
SHOTS = {
    "08:21": ["ng_shinkansen"],
    "10:35": ["ng_atsuta", "ng_atsuta_dec", "ng_atsuta_jan", "ng_atsuta2", "ng_atsuta_dec2"],
    "11:15": ["ng_kishimen"],
    "11:50": ["ng_hitsu2", "ng_hitsu", "ng_hitsu3"],
    "13:10": ["ng_arcade", "ng_banshoji", "ng_arcade_ny"],
    "14:05": ["ng_dango", "ng_uiro", "ng_tenmusu"],
    "14:20": ["ng_osu", "ng_osu2", "ng_osu3"],
    "16:00": ["ng_bath"],
    "17:00": ["ng_lights", "ng_tunnel", "ng_chapel", "ng_reflect", "ng_park", "ng_begonia", "ng_fuji"],
    "19:25": ["ng_ebi", "ng_ebi2"],
}
TIPS = {
    "17:00": "Be at the pond by the chapel just before the lights come on, for the blue sky and the reflections. In the tunnel, hold the camera low. Tripods aren't allowed when it's crowded.",
}
BOOK[S] = [
    ("Shinkansen seats, both ways", "advisable",
     "¥11,500 each way for an ordinary reserved seat. JR Central's Dec 24 table showed seats on every morning train out, while some evening trains back were starting to fill. Aim for Nozomi 127 at 8:21 and Nozomi 494 at 20:33."),
    ("Dinner at Maruha Shokudo (optional)", "optional",
     "The JR Nagoya Station shop takes weekday bookings by phone from 17:00. Without one, you queue."),
    ("Eel lunch, onsen, lights and buses", "none",
     "None of these can be booked. Give your name at Horaiken at 10:25, buy the Nabana ticket at a convenience store for ¥3,000, and tap Suica on the bus."),
]


def apply(trips, stop_map, legs):
    for key, f, cap in (("ng_hero", "Nabana_no_Sato_(Winter_Illumination),_Kuwana,_Mie,_Japan,_HDR,_panorama,_night_shoot_-_panoramio.jpg", "Nabana no Sato's winter lights in an earlier season, March 2013"),
                        ("ng_atsutabig", "Atsuta_Shrine.jpg", "Atsuta Shrine, April 2019"),
                        ("ng_osubig", "Ōsu_Kannon_(Naka-ku,_Nagoya)_VLux5_hdsr_102.jpg", "Osu Kannon, May 2025")):
        big = _entry(f, cap)
        big["src"] = big["src"].replace("/500px-", "/960px-")
        IMG[key] = big
    for k, v in L.items():
        legs[(S, k)] = v
    stop_map[S] = {k: v[0] for k, v in SHOTS.items()}
    FOOD[S] = ["ng_hitsu2", "ng_kishimen", "ng_dango", "ng_ebi"]
    trips.append(dict(
        slug=S, order=7.5, name="Nagoya", ja="名古屋", date="Mon Jan 4", backup="", kind="Day trip",
        tagline="Shinkansen out, New Year at Atsuta Shrine, Nagoya's eel, old arcades, then an onsen and a park full of lights.",
        hero="ng_hero", gallery=["ng_atsutabig", "ng_osubig"], shots=SHOTS, phototips=TIPS, timeline=STEPS,
        highlights=["Atsuta Shrine and eel lunch", "Osu arcades", "Onsen, then the winter lights"],
        budget="about ¥38,500", leave="7:50 from Myogadani", home="22:33 at Myogadani",
        checked="Dec 30, 2026",
        foot_note="Trains, opening days and prices were checked on Dec 30, 2026, for Jan 4. Check your train app and each place's own page on the day.",
        plan_note="Trains are for Mon Jan 4, read on Yahoo! Transit on Dec 30. The Nabana bus runs its holiday timetable that day. Walking times are estimates.",
        why_title="How the day works",
        why=("It runs in one line with no doubling back: south to the shrine, up through Osu, back to Nagoya Station, then out to Nabana and home. "
             "The shrine, the arcades and Osu Kannon are free. There is one soak, and a later bus or train behind every tight spot."),
        events=[
            "Atsuta Shrine is still in its New Year season. Hatsu-Ebisu (初えびす), the luck-in-business festival, starts there at midnight that night.",
            "Nabana no Sato's lights run until May 31, 2027. It closes on Jan 6 and 7, so Jan 4 is safe.",
            "Nagoya Castle's winter festival runs Jan 2 to 11.",
        ],
        plans=[dict(title="If you want to change the day", steps=[
            ("", "Lunch runs late", "Skip the snacks, or take the 15:50 bus. You then reach Nabana at 16:25 and can soak after the lights instead."),
            ("", "Swap Osu for Nagoya Castle", "Open 9:00 to 16:30 on Jan 4, ¥1,000. Osu is free and closer to the route, so it's the pick."),
            ("", "Rain", "The arcades are covered, and the lights stay on in the rain. Island Fuji stops in bad weather."),
            ("", "Home earlier", "Skip the sit-down dinner, buy tenmusu at the station and take the 20:05 or 20:20, which reach Tokyo at 21:42 and 21:57."),
            ("", "A bigger onsen", "Yuami no Shima (湯あみの島) at Nagashima has far more baths, 9:30 to 23:00 on Jan 4, ¥1,900 from 15:00. It's a separate site, so it costs you most of the lights."),
        ])],
        budget_lines=[
            ("Shinkansen, both ways", "¥23,000"),
            ("Trains in Tokyo and Nagoya", "¥1,056"),
            ("Bus to Nabana and back", "¥2,600"),
            ("Nabana ticket, with a ¥1,000 coupon", "¥3,000"),
            ("Onsen, after the coupon", "¥300"),
            ("Eel lunch", "¥4,950"),
            ("Kishimen, half a bowl each", "about ¥430"),
            ("Osu snacks", "about ¥700"),
            ("Dinner", "about ¥2,300"),
        ],
        sights=[
            ("Atsuta Shrine", "Open all day", "Free"),
            ("Kusanagi Hall (optional)", "9:00 to 16:30", "¥500"),
            ("Osu arcades and Banshoji", "Puppets at 14:00", "Free"),
            ("Osu Kannon", "Listed as 6:00 to 19:00", "Free"),
            ("Nabana no Sato", "10:00 to 22:00 on Jan 4", "¥3,000 in advance, ¥3,200 at the gate"),
            ("Sato no Yu onsen", "From 11:00, last entry about 21:30", "¥1,300"),
            ("Closed that day", "Higashiyama Zoo, Tokugawa Art Museum, Toyota museum", "Not in the plan"),
        ],
        food=[
            ("Atsuta Horaiken, Jingu branch", "あつた蓬莱軒 神宮店", "Outside the shrine's south gate", "Hitsumabushi, eel over rice eaten three ways, ¥4,950.", "11:00 to 19:00 last order on Jan 4", HORAI_L),
            ("Miya Kishimen", "宮きしめん 神宮店", "Inside Atsuta Shrine", "Flat Nagoya noodles in clear broth, about ¥850.", "9:00 to 17:30 on Jan 4, cash only", place(KISHI, "ChIJ-c22cxl6A2ARx4gE5g3fNxI")),
            ("Shinsuzume and Osu Uiro", "新雀本店・大須ういろ 本店", "Osu arcades", "Dango at about ¥100 a stick, and bite-size uiro.", "Shinsuzume 12:00 to 19:00, not confirmed. Osu Uiro 10:00 to 18:00 on Jan 4", place(UIRO, "ChIJJ-0iCDN3A2ARlo-bQA5PRcE")),
            ("Maruha Shokudo, JR Nagoya Station", "まるは食堂 JR名古屋駅店", "Umaimon-dori, Hirokoji exit", "Jumbo fried prawns and sashimi, about ¥2,000 to ¥2,300 a set. Backup: Yabaton for miso katsu in the Esca mall, listed as 11:00 to 22:00.", "Last order 20:30", place(MARU, "ChIJAanjZOd2A2ARGVmLD2Rf8j0")),
        ],
        watch=[
            "You can't sit on a Nozomi without a reservation that day. An unreserved ticket only lets you stand by the doors.",
            "The Nabana bus takes no standing passengers. If it's full, you wait for the next one.",
            "Horaiken can stop taking names early when the wait gets long, so go there before the shrine.",
            "Sato no Yu doesn't allow tattoos.",
            "Carry some cash: Miya Kishimen, the dango stall and Island Fuji take nothing else.",
        ],
        weather="Forecast read Dec 30 for Nagoya: sunny with some cloud, 0 to 8°C, 20% chance of rain. Nabana is open ground and cold after dark, so bring gloves and a hat for after the bath.",
    ))
