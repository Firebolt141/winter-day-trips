# -*- coding: utf-8 -*-
# Mon Jan 4 2027: Nagoya by Shinkansen, leaving after 9:00. Atsuta Shrine, eel lunch, then Nabana no Sato for its onsen and lights.
# No ramen and no arcades. Three lunch and three dinner options, all kept.
# Trains read for this date on Yahoo! Transit on Dec 30 2026 (JST). Buses from Meitetsu Bus and Mie Kotsu.
from data import IMG
import stops
from stops import PH, FOOD, PLACE, _entry
from rides import LINES, RIDES, POINTS, SLUGS, ride
from book import BOOK

S = "nagoya"
LINES.setdefault("SK", ("sq", "#0072ba", "新", "Tokaido Shinkansen"))
LINES.setdefault("NH", ("sq", "#c8102e", "NH", "Meitetsu Nagoya Line"))
LINES.setdefault("NBUS", ("bus", "#c8102e", "", "Meitetsu Bus and Mie Kotsu"))

# file: (author, licence, width). Read from the Commons API on Dec 30 2026.
stops.LIC.update({
    "Shinkansen_N700S_series_photographed_at_Higashi-Tagonoura_with_Mount_Fuji_in_the_background,_10_April_2023.jpg": ("Takeshi Aida", "CC BY-SA 2.0", 7366),
    "Atsuta_Shrine.jpg": ("Bariston", "CC BY-SA 4.0", 5938),
    "熱田神宮.jpg": ("相馬次郎師常", "CC BY-SA 4.0", 4000),
    "熱田神宮_-_panoramio.jpg": ("Roman SUZUKI", "CC BY 3.0", 2592),
    "熱田神宮_-_panoramio_(1).jpg": ("Roman SUZUKI", "CC BY 3.0", 2592),
    "熱田神宮_-_panoramio_(3).jpg": ("くろふね", "CC BY 3.0", 5184),
    "熱田神宮_-_panoramio_(5).jpg": ("くろふね", "CC BY 3.0", 5184),
    "Hitsumabushi_(22669421028).jpg": ("Jun Seita", "CC BY 2.0", 2447),
    "Hitsumabushi1.jpg": ("Kanesue", "CC BY 2.0", 4032),
    "Hitsumabushi_2.JPG": ("Banku", "CC BY-SA 3.0", 2048),
    "きよめ餅.jpg": ("Kyu3a", "CC BY-SA 4.0", 3293),
    "紅白きよめ餅_20250104_1455-1.jpg": ("円周率3パーセント", "CC BY-SA 4.0", 5472),
    "Kiyomemochi_Sohonke_Ekimae_Shop_ac_(1).jpg": ("Asturio Cantabrio", "CC BY-SA 4.0", 5848),
    "ブリ刺身定食（氷見魚市場食堂）20240330-P1040829.jpg": ("くろふね", "CC BY 4.0", 1600),
    "Soba_and_tempura_combo_(26498960080).jpg": ("pelican", "CC BY-SA 2.0", 4540),
    "ほっけのちゃんちゃん焼き定食_(2461757708).jpg": ("Yamaguchi Yoshiaki", "CC BY-SA 2.0", 1280),
    "Tekkadon_001.jpg": ("Ocdp", "CC0", 3604),
    "Tenmusu_by_m-louis_in_Aichi.jpg": ("m-louis", "CC BY-SA 2.0", 2272),
    "Nabana_no_Sato_Illumination.jpg": ("Hustvedt", "CC BY-SA 3.0", 3008),
    "Nabana_no_Sato_Chapel_Illumination.jpg": ("Hustvedt", "CC BY-SA 3.0", 3008),
    "Nabana_no_Sato_Island_Fuji_Illumination.jpg": ("Hustvedt", "CC BY-SA 3.0", 1769),
    "Nabana_no_Sato_Tunnel_Of_Light,_Nagoya,_Japan,_11-06-2025.jpg": ("Leongyy02", "CC BY 4.0", 4096),
    "View_of_Nabana-no-sato,_Nagoya,_Japan,_June_2025.jpg": ("Leongyy02", "CC BY-SA 4.0", 4096),
    "Begonia_Garden,_Nabana-no-sato,_Nagoya,_Japan,_June_2025.jpg": ("Leongyy02", "CC BY-SA 4.0", 3264),
    "Reflection_at_nabana_no_sato_2008_(3059665505).jpg": ("Emran Kassim", "CC BY 2.0", 2448),
    "Nabana_no_Sato_(Winter_Illumination),_Kuwana,_Mie,_Japan,_HDR,_panorama,_night_shoot_-_panoramio.jpg": ("carloshonda", "CC BY 3.0", 2048),
    "Kanayama_Station_south_entrance_2020-10_ac_(2).jpg": ("Asturio Cantabrio", "CC BY-SA 4.0", 5658),
    "Nagoya_Misono_street.JPG": ("Razgrad", "CC BY-SA 4.0", 6016),
    "Nagashima_Resort_Yuaminosato.jpg": ("Tokumeigakarinoaoshima", "CC BY-SA 4.0", 2560),
    "蟹江尾張温泉.jpg": ("秘密結社水曜日", "CC BY-SA 4.0", 2592),
    "Ebi_Fry_003.jpg": ("Ocdp", "CC0", 4288),
    "Fried_Shrimp_Kurofunetei.jpg": ("さえぼー", "CC BY-SA 4.0", 4032),
})
PLACE.add("ng_kiyome_shop")
PH.update({k: _entry(f, c) for k, (f, c) in {
    "ng_shinkansen": ("Shinkansen_N700S_series_photographed_at_Higashi-Tagonoura_with_Mount_Fuji_in_the_background,_10_April_2023.jpg", "An N700S Shinkansen passing Mt. Fuji, April 2023"),
    "ng_atsuta": ("Atsuta_Shrine.jpg", "Atsuta Shrine, April 2019"),
    "ng_atsuta2": ("熱田神宮.jpg", "Atsuta Shrine, March 2012"),
    "ng_atsuta_jan": ("熱田神宮_-_panoramio.jpg", "Atsuta Shrine, January 2010"),
    "ng_atsuta_jan2": ("熱田神宮_-_panoramio_(1).jpg", "Atsuta Shrine, January 2010"),
    "ng_atsuta_dec": ("熱田神宮_-_panoramio_(3).jpg", "Atsuta Shrine, December 29, 2012"),
    "ng_atsuta_dec2": ("熱田神宮_-_panoramio_(5).jpg", "Atsuta Shrine, December 29, 2012"),
    "ng_hitsu": ("Hitsumabushi_(22669421028).jpg", "Hitsumabushi, November 2015"),
    "ng_hitsu2": ("Hitsumabushi1.jpg", "Hitsumabushi, October 2020"),
    "ng_hitsu3": ("Hitsumabushi_2.JPG", "Hitsumabushi, May 2010"),
    "ng_kiyome": ("きよめ餅.jpg", "Kiyome mochi, November 2023"),
    "ng_kiyome_ny": ("紅白きよめ餅_20250104_1455-1.jpg", "The red and white New Year kiyome mochi, January 4, 2025"),
    "ng_kiyome_shop": ("Kiyomemochi_Sohonke_Ekimae_Shop_ac_(1).jpg", "The shop by Jingu-mae station, January 2023"),
    "ng_sashimi": ("ブリ刺身定食（氷見魚市場食堂）20240330-P1040829.jpg", "A sashimi set meal, this one with yellowtail, March 2024"),
    "ng_soba": ("Soba_and_tempura_combo_(26498960080).jpg", "Cold soba with tempura, April 2016"),
    "ng_fish": ("ほっけのちゃんちゃん焼き定食_(2461757708).jpg", "A cooked fish set meal, this one with hokke, May 2008"),
    "ng_tuna": ("Tekkadon_001.jpg", "Tekkadon, a tuna rice bowl"),
    "ng_tenmusu": ("Tenmusu_by_m-louis_in_Aichi.jpg", "Tenmusu, rice balls with a prawn tempura inside"),
    "ng_lights": ("Nabana_no_Sato_Illumination.jpg", "Nabana no Sato's lights in an earlier season"),
    "ng_chapel": ("Nabana_no_Sato_Chapel_Illumination.jpg", "The chapel and its lit trees in an earlier season"),
    "ng_fuji": ("Nabana_no_Sato_Island_Fuji_Illumination.jpg", "The Island Fuji viewing ride at night, in an earlier season"),
    "ng_tunnel": ("Nabana_no_Sato_Tunnel_Of_Light,_Nagoya,_Japan,_11-06-2025.jpg", "Inside the tunnel of light, June 2025"),
    "ng_park": ("View_of_Nabana-no-sato,_Nagoya,_Japan,_June_2025.jpg", "Nabana no Sato at dusk, June 2025"),
    "ng_begonia": ("Begonia_Garden,_Nabana-no-sato,_Nagoya,_Japan,_June_2025.jpg", "The Begonia Garden, June 2025"),
    "ng_reflect": ("Reflection_at_nabana_no_sato_2008_(3059665505).jpg", "Lights mirrored in the water, November 2008"),
    "ng_bath": ("Yakushi-yu_open-air_bath_01.jpg", "An outdoor rock bath in another onsen town. Not a photo of Sato no Yu"),
    "ng_kanayama": ("Kanayama_Station_south_entrance_2020-10_ac_(2).jpg", "Kanayama station, where the free shuttle leaves, October 2020. Not a photo of the baths"),
    "ng_fushimi": ("Nagoya_Misono_street.JPG", "Misono street in Fushimi, the hotel's area, April 2016. Not a photo of the hotel"),
    "ng_yuami": ("Nagashima_Resort_Yuaminosato.jpg", "The Nagashima resort, with its onsen building, November 2023"),
    "ng_owari": ("蟹江尾張温泉.jpg", "The Owari Onsen gate in Kanie, November 2018"),
    "ng_ebi": ("Ebi_Fry_003.jpg", "Ebi fry, breaded fried prawns"),
    "ng_ebi2": ("Fried_Shrimp_Kurofunetei.jpg", "Fried prawns with tartar sauce, August 2023"),
}.items()})


def place(q, pid):
    return f"https://www.google.com/maps/search/?api=1&query={q}&query_place_id={pid}"


def go(a, b, mode="walking"):
    return f"https://www.google.com/maps/dir/?api=1&origin={a}&destination={b}&travelmode={mode}"


HORAI, HONGU, KIYO = "35.12227,136.9085645", "35.1266916,136.9086904", "35.1264325,136.9111846"
SATO, MARU, MBC = "35.0806813,136.7043514", "35.1694466,136.8829714", "35.1683722,136.8843556"
HORAI_L = place(HORAI, "ChIJAQBwxBh6A2ARcxKia4ZEwwI")
MATSU_L = place("35.1203017,136.9092333", "ChIJWbmdbiJ6A2ARhqiLti9TL3E")
NAO_L = place("35.1229618,136.9109921", "ChIJ0zsOahh6A2ARoIBod3qB3cg")
SUZU_L = place("35.1696795,136.8803048", "ChIJGbVJGuZ2A2ARTstde4lrLYE")
MAGU_L = place("35.1693976,136.8804263", "ChIJGbVJGuZ2A2AR5h-lnsgfGMk")
MARU_L = place(MARU, "ChIJAanjZOd2A2ARGVmLD2Rf8j0")
KIYO_L = place(KIYO, "ChIJUQfmIBp6A2ARpN-FSkIfTvs")

STEPS = [
    ("09:06", "Myogadani 9:06 → Tokyo 9:19", "茗荷谷→東京", "", "東京駅", "go"),
    ("09:39", "Tokyo 9:39 → Nagoya 11:15", "東京→名古屋", "", "名古屋駅", "go"),
    ("11:30", "Meitetsu Nagoya 11:30 → Jingu-mae 11:37", "名鉄名古屋→神宮前", "", "神宮前駅", "go"),
    ("11:37", "Jingu-mae 11:37 → Atsuta Shrine south gate 11:45", "神宮前駅→熱田神宮 南門", "", go("神宮前駅", HORAI), "go"),
    ("11:45", "Choose your lunch", "昼ごはんを決める", "", HORAI_L, "tip"),
    ("11:55", "Atsuta Shrine", "熱田神宮", "", place(HONGU, "ChIJh1WR02B7A2ARLkpep5s6axw"), "see"),
    ("12:45", "Lunch, pick one of three", "松島・那央人・あつた蓬莱軒", "", "", "eat"),
    ("13:50", "Lunch 13:50 → Kiyome Saryo 14:03", "昼ごはん→喜与女茶寮", "", go(HORAI, KIYO), "go"),
    ("14:05", "Kiyome mochi and matcha", "きよめ餅 喜与女茶寮", "", KIYO_L, "eat"),
    ("14:42", "Jingu-mae 14:42 → Meitetsu Nagoya 14:51", "神宮前→名鉄名古屋", "", "名鉄名古屋駅", "go"),
    ("15:20", "Meitetsu Bus Center 15:20 → Nabana no Sato 15:55", "名鉄バスセンター→なばなの里", "", "なばなの里", "go"),
    ("16:00", "Soak at Sato no Yu", "なばなの里 里の湯", "", place(SATO, "ChIJ-3atO_maA2ARA8TUvClfW3g"), "see"),
    ("17:00", "Nabana no Sato lights", "なばなの里 イルミネーション", "", "なばなの里", "see"),
    ("18:35", "Nabana no Sato 18:35 → Meitetsu Bus Center 19:15", "なばなの里→名鉄バスセンター", "", place(MBC, "ChIJE14oCt52A2ARapZgCk-A75o"), "go"),
    ("19:25", "Dinner at Nagoya Station, pick one of three", "鈴波・鮪小屋本店・まるは食堂", "", "", "eat"),
    ("20:33", "Nagoya 20:33 → Tokyo 22:09", "名古屋→東京", "", "東京駅", "go"),
    ("22:21", "Tokyo 22:21 → Myogadani 22:33", "東京→茗荷谷", "", "茗荷谷駅", "go"),
]
L = {"09:06": ("train", "13 min, no change", "¥178"), "09:39": ("train", "1h36", "¥11,500 reserved"), "11:30": ("train", "7 min, no change", "¥250"),
     "11:37": ("walk", "about 8 min", "Free"), "13:50": ("walk", "up to 13 min", "Free"), "14:42": ("train", "9 min, no change", "¥250"),
     "15:20": ("bus", "35 min", "¥1,300"), "18:35": ("bus", "about 40 min", "¥1,300"),
     "20:33": ("train", "1h36", "¥11,500 reserved"), "22:21": ("train", "12 min, no change", "¥178")}

MYO, TYO, NGO = ("Myogadani", "茗荷谷"), ("Tokyo", "東京"), ("Nagoya", "名古屋")
MNG, JGM = ("Meitetsu Nagoya", "名鉄名古屋"), ("Jingu-mae", "神宮前")
BC, NAB = ("Meitetsu Bus Center", "名鉄バスセンター"), ("Nabana no Sato", "なばなの里")


def mp(r, o, d):
    r["map"] = f"https://www.google.com/maps/dir/?api=1&origin={o}&destination={d}&travelmode=transit"
    return r


SLUGS.add(S)
RIDES.update({
    (S, "09:06"): [ride("M", "9:06", MYO, TYO, "9:19", ("Ogikubo-bound", "荻窪行"), "Platform 1", "23", "Six stops.")],
    (S, "09:39"): [ride("SK", "9:39", TYO, NGO, "11:15", ("Hakata-bound", "博多行"), "Platform 17", "", "Arrives on platform 16.", "Nozomi 139 のぞみ139号")],
    (S, "11:30"): [ride("NH", "11:30", MNG, JGM, "11:37", ("Central Japan Airport-bound", "中部国際空港行"), "Platform 4", "", "Limited express (特急). Arrives on platform 3.")],
    (S, "14:42"): [ride("NH", "14:42", JGM, MNG, "14:51", ("Yatomi-bound", "弥富行"), "Platform 1", "", "Three stops.")],
    (S, "15:20"): [mp(ride("NBUS", "15:20", BC, NAB, "15:55", ("Nabana no Sato, Nagashima Onsen", "なばなの里・長島温泉方面"), "4F, stop 22", "", "No bookings and no standing. Tap Suica when you board.", "Meitetsu Bus and Mie Kotsu"), MBC, "なばなの里")],
    (S, "18:35"): [mp(ride("NBUS", "18:35", NAB, BC, "19:15", ("Nagoya, Meitetsu Bus Center", "名古屋 名鉄バスセンター行"), "Stop 1", "", "", "Meitetsu Bus and Mie Kotsu"), "なばなの里", MBC)],
    (S, "20:33"): [ride("SK", "20:33", NGO, TYO, "22:09", ("Tokyo-bound", "東京行"), "Platform 15", "", "Arrives on platform 18.", "Nozomi 494 のぞみ494号")],
    (S, "22:21"): [ride("M", "22:21", TYO, MYO, "22:33", ("Ikebukuro-bound", "池袋行"), "Platform 2", "17", "Six stops.")],
})
POINTS.update({(S, k): v for k, v in {
    "09:06": ["Gives you 20 minutes at Tokyo to reach the Shinkansen and buy a coffee.",
              ("Meeting up", "By the Shinkansen gates at Tokyo at 9:25, or in your seats.")],
    "09:39": ["Mt. Fuji is on the right, about 45 minutes in. Seats D and E are on that side.",
              ("Reserved only", "Every Nozomi is all-reserved until Jan 5, so you need seats before you board."),
              ("Nearby trains", "9:30 gets in at 11:09, 9:45 at 11:23, and 9:48 at 11:25.")],
    "11:30": ["Follow the signs for Meitetsu (名鉄). It's a separate station next door, about 8 minutes on foot.",
              "Trains run every few minutes, so any one that stops at Jingu-mae is fine."],
    "11:37": ["Head south beside the shrine to the south gate (南門)."],
    "11:45": [("Want Horaiken?", "Give your name at its counter now, by the south gate, then see the shrine while you wait."),
              ("Want Naoto or Matsushima?", "See the shrine first and walk over for 12:45. Both stop serving lunch early."),
              ("Hungry already?", "Go straight to Naoto or Matsushima, and do the shrine after.")],
    "11:55": [("Free", "The grounds are open all day."),
              ("See", "The main hall at the end of the forest path, the 1,000-year-old camphor tree (大楠), and Nobunaga's wall (信長塀)."),
              ("New Year", "Still first-visit season, so expect people. Food stalls usually stay until about Jan 5, but this year's dates aren't confirmed."),
              ("Long wait?", "Kusanagi Hall of swords (草薙館), ¥500, 9:00 to 16:30.")],
    "12:45": [("Matsushima 松島", "Sashimi and tempura set meals, about ¥1,000 to ¥2,000. Lunch 11:00 to 13:40 on Mondays.", MATSU_L),
              ("Naoto 那央人", "Handmade soba with seafood tempura, about ¥1,000 to ¥2,000, cash. Be seated by 13:00, because listings differ on when lunch ends.", NAO_L),
              ("Atsuta Horaiken あつた蓬莱軒", "Hitsumabushi, grilled eel over rice, ¥4,950, or a sashimi set from ¥3,600. Waits of 1 to 2 hours are normal. Open until 19:00 last order on Jan 4.", HORAI_L),
              ("Check first", "Matsushima and Naoto haven't posted New Year hours. Horaiken is confirmed open, so it's the backup.")],
    "14:05": [("Eat", "The shrine's own sweet: soft rice cake around smooth red bean paste, with a bowl of matcha."),
              ("Where", "One minute from Jingu-mae station. There's a takeaway counter too."),
              ("Open", "9:00 to 18:00, last order 17:30, closed Wednesdays. New Year hours aren't posted."),
              ("Cost", "Not listed online, so allow about ¥800."),
              ("Lunch ran late?", "Skip the sit-down and buy a few to take with you.")],
    "14:42": ["You then have 29 minutes to buy the Nabana tickets and find the bus.",
              ("Running early", "The 14:09 gets in at 14:17, for the 14:40 bus. That's 40 more minutes at Nabana."),
              ("Running late", "Trains run every few minutes, and the next buses are at 15:50 and 16:20.")],
    "15:20": ["The bus center is on the 4th floor of the Meitetsu building, by Meitetsu Nagoya station.",
              ("If it's full", "The next ones leave at 15:50 and 16:20."),
              ("Tickets", "Buy the Nabana ticket at a 7-Eleven or FamilyMart on the way: ¥3,000 instead of ¥3,200 at the gate.")],
    "16:00": [("Soak", "Nagashima Onsen water from 1,582 m down, 61°C at the source, with outdoor rock baths and a sauna."),
              ("Cost", "¥1,300. Use the ¥1,000 coupon that comes with your park ticket and pay ¥300."),
              ("Bring", "Nothing. Face and bath towels are included."),
              ("Tattoos", "Not allowed, even covered."),
              ("Want another onsen?", "Four more are under Onsen options, below this timeline. Urban Quar keeps the lights."),
              ("Why now", "It can close its doors early when it gets busy after dark."),
              ("Be out by", "16:55, with dry hair and a warm hat.")],
    "17:00": [("Lights on", "About 17:10, when the chapel bell rings. That's last season's early-January time, and sunset is 16:54."),
              ("See", "The 200 m tunnel of light, the river of light, and this year's big show, Wild Paradise (野生の楽園), about 10 minutes long."),
              ("Warm up", "The Begonia Garden greenhouse is in your ticket."),
              ("Optional", "Island Fuji lifts you 45 m above the lights, ¥800, cash only. January hours not posted.")],
    "18:35": ["Be at the stop 10 minutes early, because nobody may stand.",
              ("Next buses", "18:50 gets in at 19:30, and 19:05 at 19:45. Both still leave time for dinner.")],
    "19:25": [("Suzunami 鈴波", "Grilled fish set meals, marinated in sweet sake lees, about ¥2,000 to ¥3,000. Last order 21:00. It closes for New Year and I couldn't confirm the dates.", SUZU_L),
              ("Maguro-goya 鮪小屋本店", "Tuna bowls and tuna set meals, about ¥1,000 to ¥2,000. Listed until 21:30, New Year hours not posted.", MAGU_L),
              ("Maruha Shokudo まるは食堂", "Jumbo fried prawns, about ¥2,300 for a set with two, or about ¥2,000 with sashimi. Last order 20:30, and confirmed open.", MARU_L),
              ("Where", "Suzunami and Maguro-goya are in the Esca mall under the Shinkansen side. Maruha is inside the JR station, by the Hirokoji exit (広小路口)."),
              ("Leave by", "20:20.")],
    "20:33": ["If dinner runs late, the 20:50 reaches Tokyo at 22:24 and the 21:06 at 22:42.",
              ("No seat?", "Hikari 664 at 20:31 has unreserved cars, ¥10,560, and arrives at 22:18.")],
    "22:21": ["You have 12 minutes to change."],
}.items()})
SHOTS = {
    "11:55": ["ng_atsuta", "ng_atsuta_dec", "ng_atsuta_jan", "ng_atsuta2", "ng_atsuta_dec2"],
    "12:45": ["ng_soba", "ng_sashimi", "ng_hitsu2"],
    "14:05": ["ng_kiyome", "ng_kiyome_ny", "ng_kiyome_shop"],
    "16:00": ["ng_bath"],
    "17:00": ["ng_tunnel", "ng_lights", "ng_chapel", "ng_reflect", "ng_park", "ng_begonia", "ng_fuji"],
    "19:25": ["ng_fish", "ng_tuna", "ng_ebi"],
}
TIPS = {
    "17:00": "Be at the pond by the chapel just before the lights come on, for the blue sky and the reflections. In the tunnel, hold the camera low. Tripods aren't allowed when it's crowded.",
}
BOOK[S] = [
    ("Main plan: reserved Nozomi, both ways", "advisable",
     "¥11,500 each way per person, ¥23,000 for the round trip. Out: Nozomi 139, Tokyo 9:39 to Nagoya 11:15. Back: Nozomi 494, Nagoya 20:33 to Tokyo 22:09, home at 22:33. On Dec 30 at 9:12, JR's seat page showed plenty of seats on both."),
    ("Other option: unreserved Hikari, both ways", "optional",
     "¥10,560 each way per person, ¥21,120 for the round trip, so ¥1,880 less. Out: Hikari 637, Tokyo 9:36 to Nagoya 11:19. Back: Hikari 664, Nagoya 20:31 to Tokyo 22:18, home by about 22:45. No booking: buy the ticket on the day and queue early, because you might stand."),
    ("Dinner at Maruha Shokudo (optional)", "optional",
     "Only if you pick Maruha. The JR Nagoya Station shop takes weekday bookings by phone from 17:00. Without one, you queue."),
    ("Onsen, lights and buses", "none",
     "None of these can be booked, and Horaiken takes no bookings for its eel. Buy the Nabana ticket at a convenience store for ¥3,000, and tap Suica on the bus."),
]


URBAN, CROWN = "35.1518106,136.9083408", "35.1664931,136.8939695"
YUAMI, OWARI = "35.0264693,136.7279166", "35.1336109,136.7769908"
SATO_L = place(SATO, "ChIJ-3atO_maA2ARA8TUvClfW3g")
# Jan 4 hours, prices and rules read on each place's own site on Dec 30 2026.
SOAKS = dict(
    title="Onsen options",
    note="All five use real onsen water. Sato no Yu is in the plan because it's right beside the lights. Urban Quar is the best swap, and it keeps the lights and dinner too. One soak is enough, so pick one.",
    maplabel="Map of the five onsen, Nagoya Station and Atsuta Shrine",
    cards=[
        dict(name="Sato no Yu", ja="なばなの里 里の湯", verdict="In the plan. Nothing changes", photo="ng_bath", map=SATO_L, facts=[
            ("Water", "Real onsen from Nagashima, with outdoor rock baths"),
            ("Jan 4", "Open from 11:00, last entry about 21:30"),
            ("Price", "¥1,300, or ¥300 with the coupon in your Nabana ticket"),
            ("Towels", "Face and bath towels included"),
            ("Tattoos", "Not allowed, even covered"),
            ("Getting there", "Inside Nabana no Sato, off the 15:20 bus"),
            ("Your day", "Soak at 16:00, lights at 17:00, dinner and the 20:33 train as planned")]),
        dict(name="Urban Quar", ja="天然温泉アーバンクア", verdict="Best swap. Keeps the lights", photo="ng_kanayama", map=place(URBAN, "ChIJ7xAGT7FwA2ARg6qfjO7YVag"), facts=[
            ("Water", "Real onsen from 800 m down, in the city"),
            ("Jan 4", "6:00 to 1:30, confirmed on its New Year notice"),
            ("Price", "¥1,400 for three hours"),
            ("Towels", "Included, with room wear"),
            ("Tattoos", "Not allowed"),
            ("Getting there", "Skip the mochi. Jingu-mae 14:01 → Kanayama 14:04, Meitetsu, ¥180. Then the free shuttle at 14:20 from subway exit 6"),
            ("Your day", "Soak until 15:25, shuttle 15:30, Kanayama 15:46 → Meitetsu Nagoya 15:50, bus 16:20. You reach Nabana at about 16:55, just before the lights. Dinner and the 20:33 train stay"),
            ("Watch", "Leave lunch by 13:45 for the 14:01 train. The next shuttle is 14:40")]),
        dict(name="Nagoya Crown Hotel", ja="三蔵の湯", verdict="Keeps the mochi and the lights, but tight", photo="ng_fushimi", map=place(CROWN, "ChIJ298XSWJ3A2ARmYFv6RwNb2E"), facts=[
            ("Water", "Real onsen from the hotel's own spring, 630 m down"),
            ("Jan 4", "Usually 15:00 to 20:00 for day visitors. New Year not confirmed, so call first"),
            ("Price", "¥1,500, New Year price not confirmed"),
            ("Towels", "Face and bath towels included"),
            ("Tattoos", "Not allowed"),
            ("Getting there", "Subway Nagoya 15:02 → Fushimi 15:04, ¥210, then 5 minutes on foot"),
            ("Your day", "About 40 minutes in the water, then the 16:20 bus. Lights, dinner and the 20:33 train stay, with little slack")]),
        dict(name="Yuami no Shima", ja="湯あみの島", verdict="The biggest. Costs you most of the lights", photo="ng_yuami", map=place(YUAMI, "ChIJUZsCz4uEA2ARZk1qMwedM7U"), facts=[
            ("Water", "Real onsen, with 17 baths"),
            ("Jan 4", "9:30 to 23:00, last entry 22:00"),
            ("Price", "¥1,900 from 15:00"),
            ("Towels", "Included. A yukata is ¥300 extra after 15:00"),
            ("Tattoos", "Not allowed, stickers included"),
            ("Getting there", "Direct bus from Meitetsu Bus Center, 4F stop 22, about 50 minutes"),
            ("Your day", "You lose most or all of the lights. Dinner and the 20:33 train need an early bus back, and I couldn't confirm those times")]),
        dict(name="Owari Onsen Tokai Center", ja="尾張温泉東海センター", verdict="Cheapest. Replaces the lights", photo="ng_owari", map=place(OWARI, "ChIJiZRICkicA2ARdNO7-axHeaE"), facts=[
            ("Water", "Real onsen, straight from the spring all the time"),
            ("Jan 4", "Listed as 13:00 to 23:00 all year, with no New Year notice"),
            ("Price", "¥750, or ¥900 if the holiday price applies"),
            ("Towels", "Extra, about ¥270 for a bath towel. Bring your own"),
            ("Tattoos", "No rule posted, so ask"),
            ("Getting there", "Kintetsu Nagoya 15:07 → Kintetsu Kanie 15:14, ¥300, then about 7 minutes by taxi"),
            ("Your day", "No lights and no Nabana ticket. Dinner and the 20:33 train are easy")]),
    ],
    pins=[["1", "Sato no Yu + lights", 35.0806813, 136.7043514, "right"], ["2", "Urban Quar", 35.1518106, 136.9083408, "left"],
          ["3", "Crown Hotel", 35.1664931, 136.8939695, "right"], ["4", "Yuami no Shima", 35.0264693, 136.7279166, "right"],
          ["5", "Owari Onsen", 35.1336109, 136.7769908, "bottom"], ["N", "Nagoya Station", 35.170694, 136.881637, "left"],
          ["A", "Atsuta Shrine", 35.1266916, 136.9086904, "left"]],
)
WEATHER = dict(
    title="Weather on Jan 4",
    lead="Dry, calm and cold, so nothing in the plan changes. Little wind is good for the reflections at the lights.",
    cols=["Nagoya", "Nabana no Sato (Kuwana)"],
    rows=[("Sky", "Sunny with some cloud", "Sunny with some cloud, clear evening"),
          ("High / low", "8°C / −1°C", "10°C / 0°C"),
          ("Rain", "20% in the morning, 10% after noon", "20% in the morning, 10% after noon"),
          ("Wind", "Light, 1 m/s", "Light, 2 m/s from the west"),
          ("After dark", "Sunset 16:53", "About 6°C at 18:00, down to 3°C by midnight")],
    wear_title="Wear:", wear="a warm coat, gloves and warm socks. You stand outside for about 90 minutes after a hot bath, so dry your hair and put on a hat.",
    source="Forecast by tenki.jp, issued Dec 30 at 10:00. It's five days out, so look again on Jan 3.",
    links=[("Nagoya forecast", "https://tenki.jp/forecast/5/26/5110/23100/10days.html"), ("Kuwana forecast", "https://tenki.jp/forecast/5/27/5310/24205/10days.html")],
)


def apply(trips, stop_map, legs):
    for key, f, cap in (("ng_hero", "Nabana_no_Sato_(Winter_Illumination),_Kuwana,_Mie,_Japan,_HDR,_panorama,_night_shoot_-_panoramio.jpg", "Nabana no Sato's winter lights in an earlier season, March 2013"),
                        ("ng_atsutabig", "Atsuta_Shrine.jpg", "Atsuta Shrine, April 2019"),
                        ("ng_trainbig", "Shinkansen_N700S_series_photographed_at_Higashi-Tagonoura_with_Mount_Fuji_in_the_background,_10_April_2023.jpg", "An N700S Shinkansen passing Mt. Fuji, April 2023")):
        big = _entry(f, cap)
        big["src"] = big["src"].replace("/500px-", "/960px-")
        IMG[key] = big
    for k, v in L.items():
        legs[(S, k)] = v
    stop_map[S] = {k: v[0] for k, v in SHOTS.items()}
    FOOD[S] = ["ng_sashimi", "ng_soba", "ng_hitsu2", "ng_fish", "ng_tuna", "ng_ebi", "ng_kiyome", "ng_tenmusu"]
    trips.append(dict(
        slug=S, soaks=SOAKS, weatherbox=WEATHER, order=7.5, name="Nagoya", ja="名古屋", date="Mon Jan 4", backup="", kind="Day trip",
        tagline="A 9 AM start, New Year at Atsuta Shrine, soba, seafood or eel, then an onsen and a park full of lights.",
        hero="ng_hero", gallery=["ng_atsutabig", "ng_trainbig"], shots=SHOTS, phototips=TIPS, timeline=STEPS,
        highlights=["Atsuta Shrine", "Onsen, then the winter lights", "Six places to eat, to pick on the day"],
        budget="¥32,500 to ¥38,500", leave="9:06 from Myogadani", home="22:33 at Myogadani",
        checked="Dec 30, 2026",
        foot_note="Trains, opening days and prices were checked on Dec 30, 2026, for Jan 4. Check your train app and each place's own page on the day.",
        plan_note="Trains are for Mon Jan 4, read on Yahoo! Transit on Dec 30. The Nabana bus runs its holiday timetable that day. Walking times are estimates.",
        why_title="How the day works",
        why=("Two main stops and no rush: south to the shrine and lunch, back through Nagoya Station, then out to Nabana. "
             "Lunch and dinner each have three options, so you can pick on the day. There is one soak, and a later bus or train behind every tight spot."),
        events=[
            "Atsuta Shrine is still in its New Year season. Hatsu-Ebisu (初えびす), the luck-in-business festival, starts there at midnight that night.",
            "Nabana no Sato's lights run until May 31, 2027. It closes on Jan 6 and 7, so Jan 4 is safe.",
            "Nagoya Castle's winter festival runs Jan 2 to 11.",
        ],
        plans=[dict(title="If you want to change the day", steps=[
            ("", "Lunch runs late", "Skip the mochi stop, or take the 15:50 bus. You then reach Nabana at 16:25 and can soak after the lights instead."),
            ("", "Lunch is quick", "Take the 14:40 bus and see the Begonia Garden before your soak."),
            ("", "Rain", "The lights stay on in the rain, and the Begonia Garden and the onsen are indoors. Island Fuji stops in bad weather."),
            ("", "Home earlier", "Skip the sit-down dinner, buy tenmusu at the station and take the 20:09 or 20:20, which reach Tokyo at 21:45 and 21:57."),
            ("", "Bus or local trains", "The 9:30 bus from Tokyo Station reaches Nagoya at 14:45, about ¥5,000 to ¥5,800 each way. Local trains are ¥6,490 and arrive at 15:43. Both cost you the shrine and lunch."),
            ("", "A different onsen", "See Onsen options below. Urban Quar in the city keeps the lights, and Yuami no Shima is the biggest but costs you most of them."),
        ])],
        budget_lines=[
            ("Shinkansen, both ways", "¥23,000"),
            ("Trains in Tokyo and Nagoya", "¥856"),
            ("Bus to Nabana and back", "¥2,600"),
            ("Nabana ticket, with a ¥1,000 coupon", "¥3,000"),
            ("Onsen, after the coupon", "¥300"),
            ("Lunch", "¥1,000 to ¥4,950"),
            ("Kiyome mochi and matcha", "about ¥800, not confirmed"),
            ("Dinner", "¥1,000 to ¥3,000"),
        ],
        sights=[
            ("Atsuta Shrine", "Open all day", "Free"),
            ("Kusanagi Hall (optional)", "9:00 to 16:30", "¥500"),
            ("Nabana no Sato", "10:00 to 22:00 on Jan 4", "¥3,000 in advance, ¥3,200 at the gate"),
            ("Sato no Yu onsen", "From 11:00, last entry about 21:30", "¥1,300"),
            ("Closed that day", "Higashiyama Zoo, Tokugawa Art Museum, Toyota museum", "Not in the plan"),
        ],
        food=[
            ("Lunch: Matsushima", "松島", "South of the shrine, near Atsuta Jingu Temma-cho station", "Sashimi and tempura set meals, about ¥1,000 to ¥2,000.", "Mondays 11:00 to 13:40. New Year hours not posted", MATSU_L),
            ("Lunch: Naoto", "手打ちそば天ぷら 那央人", "By the shrine's south side", "Handmade soba with seafood tempura, about ¥1,000 to ¥2,000. Bring cash.", "Lunch from 11:00, be there by 13:00. Closed Thursdays. New Year hours not posted", NAO_L),
            ("Lunch: Atsuta Horaiken", "あつた蓬莱軒 神宮店", "Outside the shrine's south gate", "Hitsumabushi, eel over rice eaten three ways, ¥4,950. Sashimi set from ¥3,600.", "11:00 to 19:00 last order on Jan 4", HORAI_L),
            ("Dinner: Suzunami", "鈴波 エスカ店", "Esca mall, Nagoya Station", "Grilled fish set meals, marinated in sweet sake lees, a Nagoya favourite. About ¥2,000 to ¥3,000.", "16:30 to 21:00 last order. Closes for New Year, dates not confirmed", SUZU_L),
            ("Dinner: Maguro-goya", "鮪小屋本店 エスカ店", "Esca mall, Nagoya Station", "Tuna bowls, fried tuna and tuna set meals, about ¥1,000 to ¥2,000.", "Listed as 11:00 to 21:30. New Year hours not posted", MAGU_L),
            ("Dinner: Maruha Shokudo", "まるは食堂 JR名古屋駅店", "JR Nagoya Station, by the Hirokoji exit", "Jumbo fried prawns, or a set with sashimi, about ¥2,000 to ¥2,300.", "Last order 20:30 on Jan 4", MARU_L),
            ("Kiyome Saryo", "喜与女茶寮（きよめ餅総本家）", "By Jingu-mae station", "Kiyome mochi with matcha, the shrine's own rice cake.", "9:00 to 18:00, last order 17:30. New Year hours not posted", KIYO_L),
            ("Senju tenmusu, for the train", "天むす 千寿 エスカ", "Esca mall, Nagoya Station", "Small rice balls with a prawn tempura inside, if you skip the sit-down dinner.", "Listed as 10:00 to 20:30", "天むす 千寿 エスカ 名古屋"),
        ],
        watch=[
            "You can't sit on a Nozomi without a reservation that day. An unreserved ticket only lets you stand by the doors.",
            "The Nabana bus takes no standing passengers. If it's full, you wait for the next one.",
            "If you want Horaiken, go there before the shrine. It's busiest around noon and can stop taking names early.",
            "Sato no Yu doesn't allow tattoos.",
            "Carry some cash. Naoto doesn't take cards, and Island Fuji is cash only.",
        ],
        weather="Sunny with some cloud and dry, 8°C at most, and about 6°C at the lights. The full forecast is at the top of the page. Nabana is open ground and cold after dark, so bring gloves and a hat for after the bath.",
    ))
