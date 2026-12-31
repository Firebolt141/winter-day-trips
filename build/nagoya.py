# -*- coding: utf-8 -*-
# Mon Jan 4 2027: Nagoya by Shinkansen, leaving after 9:00. A solo morning at Nagoya Castle's winter festival, meet at 14:00 at Jingu-mae,
# Atsuta Shrine together, then Nabana no Sato for its onsen and lights.
# No ramen and no arcades. Light lunch at the castle, four dinner options. The three Atsuta lunches stay for the shrine version.
# Trains read for this date on Yahoo! Transit on Dec 30 and 31 2026 (JST). Buses from Meitetsu Bus and Mie Kotsu.
from data import IMG
import stops
from stops import PH, FOOD, PLACE, _entry
from rides import LINES, RIDES, POINTS, SLUGS, ride
from book import BOOK

S = "nagoya"
LINES.setdefault("SK", ("sq", "#0072ba", "新", "Tokaido Shinkansen"))
LINES.setdefault("NH", ("sq", "#c8102e", "NH", "Meitetsu Nagoya Line"))
LINES.setdefault("HG", ("ring", "#e8a400", "H", "Subway Higashiyama Line"))
LINES.setdefault("MJ", ("ring", "#8a5fa8", "M", "Subway Meijo Line"))
LINES.setdefault("NBUS", ("bus", "#c8102e", "", "Meitetsu Bus and Mie Kotsu"))

# file: (author, licence, width). Read from the Commons API on Dec 30 2026.
stops.LIC.update({
    "Shinkansen_N700S_series_photographed_at_Higashi-Tagonoura_with_Mount_Fuji_in_the_background,_10_April_2023.jpg": ("Takeshi Aida", "CC BY-SA 2.0", 7366),
    "180330_Tenshu_and_Honmaru_Goten_of_Nagoya_castle.jpg": ("名古屋太郎", "CC BY-SA 4.0", 7360),
    "Nagoya_Castle_6.jpg": ("Bariston", "CC BY-SA 4.0", 6048),
    "Yakatabune_painted_on_the_sliding_doors_of_Honmaru_Palace_of_Nagoya_Castle.jpg": ("KKPCW", "CC BY-SA 4.0", 1600),
    "名古屋城本丸御殿.jpg": ("岩田誠治", "CC0", 7559),
    "Zoni_by_atmo_in_Nagoya.jpg": ("atmo", "CC BY 2.0", 3008),
    "きしめん＠名古屋駅.jpg": ("A_CUVE", "CC BY-SA 2.0", 5184),
    "A_big_mannequin_in_Japan..jpg": ("くーさん", "CC BY 2.0", 3456),
    "ナナちゃん人形_名鉄WAO_20250201_1831-2.jpg": ("円周率3パーセント", "CC BY-SA 4.0", 5472),
    "SCMaglev_and_Railway_Park_in_Aichi_Prefecture.jpg": ("Bariston", "CC BY-SA 4.0", 6016),
    "Steel_Dragon_2000.JPG": ("Alpsdake", "CC BY-SA 4.0", 5184),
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
    "ng_castle": ("180330_Tenshu_and_Honmaru_Goten_of_Nagoya_castle.jpg", "Nagoya Castle's keep and Honmaru Palace, March 2018"),
    "ng_castle2": ("Nagoya_Castle_6.jpg", "Nagoya Castle, June 2022"),
    "ng_palace": ("Yakatabune_painted_on_the_sliding_doors_of_Honmaru_Palace_of_Nagoya_Castle.jpg", "Painted doors inside Honmaru Palace, June 2018"),
    "ng_palace2": ("名古屋城本丸御殿.jpg", "Honmaru Palace, July 2026"),
    "ng_zoni": ("Zoni_by_atmo_in_Nagoya.jpg", "Ozoni, New Year rice cake soup, made in Nagoya, January 4, 2007"),
    "ng_kishimen": ("きしめん＠名古屋駅.jpg", "Kishimen, Nagoya's flat noodles, August 2012"),
    "ng_nana": ("A_big_mannequin_in_Japan..jpg", "Nana-chan, January 2013. The outfit changes all the time"),
    "ng_nana2": ("ナナちゃん人形_名鉄WAO_20250201_1831-2.jpg", "Nana-chan after dark, February 2025"),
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


HORAI, HONGU = "35.12227,136.9085645", "35.1266916,136.9086904"
CASTLE, NANA = "35.1835976,136.8977217", "35.1683462,136.8847785"
CASTLE_L = place(CASTLE, "ChIJr9QAED93A2ARfN3Owsq_rmY")
NANA_L = place(NANA, "ChIJKZp9c952A2AR0qZTgFwI-5U")
KIYO_L = place("35.1264325,136.9111846", "ChIJUQfmIBp6A2ARpN-FSkIfTvs")
RAIL_L = place("35.0491384,136.8509152", "ChIJ9W5bFM94A2ARkrOUnGq06Ew")
ANI_L = place("35.1085581,136.8828413", "ChIJfUJxu895A2AR7NSAWkYEcHo")
SPALAND_L = place("35.0275865,136.7273744", "ChIJ9dcckoyEA2ARARABNVbmkK8")
SHRINE_L = place(HONGU, "ChIJh1WR02B7A2ARLkpep5s6axw")
BINCHO_L = place("35.169562,136.8807818", "ChIJGbVJGuZ2A2ARXPTamgPwuV8")
SATO, MARU, MBC = "35.0806813,136.7043514", "35.1694466,136.8829714", "35.1683722,136.8843556"
HORAI_L = place(HORAI, "ChIJAQBwxBh6A2ARcxKia4ZEwwI")
MATSU_L = place("35.1203017,136.9092333", "ChIJWbmdbiJ6A2ARhqiLti9TL3E")
NAO_L = place("35.1229618,136.9109921", "ChIJ0zsOahh6A2ARoIBod3qB3cg")
SUZU_L = place("35.1696795,136.8803048", "ChIJGbVJGuZ2A2ARTstde4lrLYE")
MAGU_L = place("35.1693976,136.8804263", "ChIJGbVJGuZ2A2AR5h-lnsgfGMk")
MARU_L = place(MARU, "ChIJAanjZOd2A2ARGVmLD2Rf8j0")

STEPS = [
    ("09:06", "Myogadani 9:06 → Tokyo 9:19", "茗荷谷→東京", "", "東京駅", "go"),
    ("09:39", "Tokyo 9:39 → Nagoya 11:15", "東京→名古屋", "", "名古屋駅", "go"),
    ("11:32", "Solo: Nagoya 11:32 → Nagoyajo 11:42", "名古屋→名古屋城", "", CASTLE_L, "go"),
    ("11:50", "Solo: Nagoya Castle winter festival", "名古屋城 冬まつり", "", CASTLE_L, "see"),
    ("12:30", "Solo: a light lunch at the castle", "鯱食堂・麺類食堂", "", CASTLE_L, "eat"),
    ("13:29", "Solo: Nagoyajo 13:29 → Jingu-mae 13:49", "名古屋城→神宮前", "", KIYO_L, "go"),
    ("14:00", "Meet at Jingu-mae station, west exit", "神宮前駅 西口で待ち合わせ", "", KIYO_L, "tip"),
    ("14:05", "Atsuta Shrine together", "熱田神宮", "", SHRINE_L, "see"),
    ("14:55", "Kiyome mochi to go", "きよめ餅総本家", "", KIYO_L, "eat"),
    ("15:15", "Jingu-mae 15:15 → Meitetsu Nagoya 15:23", "神宮前→名鉄名古屋", "", NANA_L, "go"),
    ("15:50", "Meitetsu Bus Center 15:50 → Nabana no Sato 16:25", "名鉄バスセンター→なばなの里", "", "なばなの里", "go"),
    ("16:30", "Soak at Sato no Yu", "なばなの里 里の湯", "", place(SATO, "ChIJ-3atO_maA2ARA8TUvClfW3g"), "see"),
    ("17:20", "Nabana no Sato lights", "なばなの里 イルミネーション", "", "なばなの里", "see"),
    ("18:35", "Nabana no Sato 18:35 → Meitetsu Bus Center 19:15", "なばなの里→名鉄バスセンター", "", place(MBC, "ChIJE14oCt52A2ARapZgCk-A75o"), "go"),
    ("19:25", "Dinner at Nagoya Station, pick one of four", "鈴波・鮪小屋本店・まるは食堂・備長", "", "", "eat"),
    ("20:33", "Nagoya 20:33 → Tokyo 22:09", "名古屋→東京", "", "東京駅", "go"),
    ("22:21", "Tokyo 22:21 → Myogadani 22:33", "東京→茗荷谷", "", "茗荷谷駅", "go"),
]
L = {"09:06": ("train", "13 min, no change", "¥178"), "09:39": ("train", "1h36", "¥11,500 reserved"), "11:32": ("train", "10 min, 1 change", "¥240"),
     "13:29": ("train", "20 min, 1 change", "¥420"), "15:15": ("train", "8 min, no change", "¥250"), "15:50": ("bus", "35 min", "¥1,300"),
     "18:35": ("bus", "about 40 min", "¥1,300"),
     "20:33": ("train", "1h36", "¥11,500 reserved"), "22:21": ("train", "12 min, no change", "¥178")}

MYO, TYO, NGO = ("Myogadani", "茗荷谷"), ("Tokyo", "東京"), ("Nagoya", "名古屋")
SKE, NJO, KNY = ("Sakae", "栄"), ("Nagoyajo", "名古屋城"), ("Kanayama", "金山")
MNG, JGM = ("Meitetsu Nagoya", "名鉄名古屋"), ("Jingu-mae", "神宮前")
BC, NAB = ("Meitetsu Bus Center", "名鉄バスセンター"), ("Nabana no Sato", "なばなの里")


def mp(r, o, d):
    r["map"] = f"https://www.google.com/maps/dir/?api=1&origin={o}&destination={d}&travelmode=transit"
    return r


SLUGS.add(S)
RIDES.update({
    (S, "09:06"): [ride("M", "9:06", MYO, TYO, "9:19", ("Ogikubo-bound", "荻窪行"), "Platform 1", "23", "Six stops.")],
    (S, "09:39"): [ride("SK", "9:39", TYO, NGO, "11:15", ("Hakata-bound", "博多行"), "Platform 17", "", "Arrives on platform 16.", "Nozomi 139 のぞみ139号")],
    (S, "11:32"): [ride("HG", "11:32", NGO, SKE, "11:36", ("Fujigaoka-bound", "藤が丘行"), "Platform 1", "", "Two stops."),
                   ride("MJ", "11:39", SKE, NJO, "11:42", ("Clockwise, for Nagoyajo and Ozone", "右回り 名古屋城・大曽根方面"), "Platform 4", "", "Two stops. Leave by exit 7, then 5 minutes on foot to the East Gate (東門).")],
    (S, "13:29"): [ride("MJ", "13:29", NJO, KNY, "13:40", ("Counterclockwise, for Sakae and Kanayama", "左回り 栄・金山方面"), "Platform 1", "", "Six stops."),
                   ride("NH", "13:47", KNY, JGM, "13:49", ("Toyohashi-bound", "豊橋行"), "Platform 4", "", "Express (急行), one stop.")],
    (S, "15:15"): [ride("NH", "15:15", JGM, MNG, "15:23", ("Shin-Unuma-bound", "新鵜沼行"), "Platform 1", "", "Rapid limited express (快速特急), two stops. Unreserved cars need no extra ticket.")],
    (S, "15:50"): [mp(ride("NBUS", "15:50", BC, NAB, "16:25", ("Nabana no Sato", "なばなの里方面"), "4F, stop 22", "", "No bookings and no standing. Tap Suica when you board.", "Meitetsu Bus and Mie Kotsu"), MBC, "なばなの里")],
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
    "11:32": [("Split up here", "Agree on Jingu-mae station, west exit, at 14:00 before you part."),
              "You have 17 minutes to find the subway. Follow the yellow Higashiyama Line signs.",
              ("Missed it?", "Trains run every few minutes, and any one going this way works.")],
    "11:50": [("Cost", "¥1,000 to get in. Open 9:00 to 16:30."),
              ("Play", "Shuriken throwing, archery, ball toss, spinning tops and other New Year games, 9:00 to 16:30. Bring some cash."),
              ("Shows", "Street performers in the Nishinomaru area, 10:00 to 16:00."),
              ("See", "Honmaru Palace and its gold painted rooms, and the southwest turret (西南隅櫓), which only opens on special days like this. Last entry 16:00 to 16:15."),
              ("Closed", "The main keep. You see it from outside.")],
    "12:30": [("Shachi Shokudo 鯱食堂", "The festival's own stall: rice cake soup (お雑煮), grilled mochi and sweet amazake. 9:00 to 16:30.", CASTLE_L),
              ("Noodle hall 麺類食堂", "Kishimen, Nagoya's flat noodles, also inside the castle. Normally 10:00 to 16:00 last order, New Year hours not posted.", CASTLE_L),
              ("Keep it light", "Dinner is at 19:25 and the eel is one of the choices."),
              ("Leave by", "13:20, for the 13:29 subway.")],
    "13:29": [("Coming from Nagoya Station", "It's one ride: Meitetsu Nagoya 13:41 → Jingu-mae 13:49, platform 4, ¥250."),
              ("Missed it?", "Both lines run every few minutes.")],
    "14:00": [("Why here", "The shrine's east gate is about 3 minutes away, and it saves going back to Nagoya Station first."),
              ("Where", "The west exit (西口) is the shrine side. The Kiyome mochi shop is one minute away, if you need a landmark."),
              ("Rather meet at Nagoya Station?", "Meet at Nana-chan (ナナちゃん人形), the 6 m tall white mannequin in front of Meitetsu, and ride out together. It costs you about 20 minutes at the shrine.", NANA_L)],
    "14:05": [("Free", "The grounds are open all day."),
              ("See", "The main hall at the end of the forest path, the 1,000-year-old camphor tree (大楠), and Nobunaga's wall (信長塀)."),
              ("How busy", "Guides call Jan 4 calmer than Jan 1 to 3, but it's still New Year season. Nobody publishes waiting times for the day."),
              ("Food stalls", "Usually there until about Jan 5. This year's dates aren't confirmed."),
              ("Long line?", "Pray from the side or skip the line, and be back at the station by 15:05.")],
    "14:55": [("Eat", "The shrine's own sweet: soft rice cake around smooth red bean paste. Buy a few for the bus."),
              ("Where", "One minute from Jingu-mae station. New Year hours aren't posted.")],
    "15:15": ["You then have 27 minutes to buy the Nabana tickets and find the bus.",
              ("Crowded station?", "Trains run every few minutes, and staff may hold people back on busy New Year days. The next bus is at 16:20.")],
    "15:50": ["The bus center is on the 4th floor of the Meitetsu building, up from the door beside Nana-chan.",
              ("Tickets", "Buy the Nabana ticket at a 7-Eleven or FamilyMart on the way: ¥3,000 instead of ¥3,200 at the gate."),
              ("Early?", "The 15:20 gets in at 15:55."),
              ("If it's full", "The 16:20 gets in at 16:55, and then you soak after the lights or not at all.")],
    "16:30": [("Soak", "Nagashima Onsen water from 1,582 m down, 61°C at the source, with outdoor rock baths and a sauna."),
              ("Cost", "¥1,300. Use the ¥1,000 coupon that comes with your park ticket and pay ¥300."),
              ("Bring", "Nothing. Face and bath towels are included."),
              ("Tattoos", "Not allowed, even covered."),
              ("Want another onsen?", "Four more are under Onsen options, below this timeline."),
              ("Go straight there", "It can close its doors early when it gets busy after dark."),
              ("Meet again", "17:15 at the bath entrance, with dry hair and a warm hat.")],
    "17:20": [("Lights on", "They come on at about 17:10, going by last season's early January. Sunset is 16:54, so there may still be some blue in the sky."),
              ("See", "The 200 m tunnel of light, the river of light, and this year's big show, Wild Paradise (野生の楽園), about 10 minutes long."),
              ("Warm up", "The Begonia Garden greenhouse is in your ticket."),
              ("Optional", "Island Fuji lifts you 45 m above the lights, ¥800, cash only. January hours not posted.")],
    "18:35": ["Be at the stop 10 minutes early, because nobody may stand.",
              ("Next buses", "18:50 gets in at 19:30, and 19:05 at 19:45. Both give you more lights and still leave time for dinner.")],
    "19:25": [("Suzunami 鈴波", "Grilled fish set meals, marinated in sweet sake lees, about ¥2,000 to ¥3,000. Last order 21:00. It closes for New Year and I couldn't confirm the dates.", SUZU_L),
              ("Maguro-goya 鮪小屋本店", "Tuna bowls and tuna set meals, about ¥1,000 to ¥2,000. Listed until 21:30, New Year hours not posted.", MAGU_L),
              ("Maruha Shokudo まるは食堂", "Jumbo fried prawns, about ¥2,300 for a set with two, or about ¥2,000 with sashimi. Last order 20:30, and confirmed open.", MARU_L),
              ("Hitsumabushi Bincho ひつまぶし 備長", "Grilled eel over rice, Nagoya's most famous dish, about ¥3,000 to ¥6,000. Last order about 21:00, Jan 4 hours not confirmed.", BINCHO_L),
              ("Where", "Suzunami, Maguro-goya and Bincho are in the Esca mall under the Shinkansen side. Maruha is inside the JR station, by the Hirokoji exit (広小路口)."),
              ("Leave by", "20:20.")],
    "20:33": ["If dinner runs late, the 20:50 reaches Tokyo at 22:24 and the 21:06 at 22:42.",
              ("No seat?", "Hikari 664 at 20:31 has unreserved cars, ¥10,560, and arrives at 22:18.")],
    "22:21": ["You have 12 minutes to change."],
}.items()})
SHOTS = {
    "11:50": ["ng_castle", "ng_palace", "ng_palace2", "ng_castle2"],
    "12:30": ["ng_zoni", "ng_kishimen"],
    "14:05": ["ng_atsuta", "ng_atsuta_dec", "ng_atsuta_jan", "ng_atsuta2"],
    "14:55": ["ng_kiyome", "ng_kiyome_ny", "ng_kiyome_shop"],
    "15:50": ["ng_nana"],
    "16:30": ["ng_bath"],
    "17:20": ["ng_tunnel", "ng_lights", "ng_chapel", "ng_reflect", "ng_park", "ng_begonia", "ng_fuji"],
    "19:25": ["ng_fish", "ng_tuna", "ng_ebi", "ng_hitsu2"],
}
TIPS = {
    "11:50": "Stand southeast of the palace to get its roof and the green-roofed keep in one frame.",
    "17:20": "Go to the pond by the chapel first, while there's still some blue in the sky, for the reflections. In the tunnel, hold the camera low. Tripods aren't allowed when it's crowded.",
}
BOOK[S] = [
    ("Main plan: reserved Nozomi, both ways", "advisable",
     "¥11,500 each way per person, ¥23,000 for the round trip. Out: Nozomi 139, Tokyo 9:39 to Nagoya 11:15. Back: Nozomi 494, Nagoya 20:33 to Tokyo 22:09, home at 22:33. On Dec 30 at 9:12, JR's seat page showed plenty of seats on both."),
    ("Other option: unreserved Hikari, both ways", "optional",
     "¥10,560 each way per person, ¥21,120 for the round trip, so ¥1,880 less. Out: Hikari 637, Tokyo 9:36 to Nagoya 11:19. Back: Hikari 664, Nagoya 20:31 to Tokyo 22:18, home by about 22:45. No booking: buy the ticket on the day and queue early, because you might stand."),
    ("Dinner at Maruha Shokudo (optional)", "optional",
     "Only if you pick Maruha. The JR Nagoya Station shop takes weekday bookings by phone from 17:00. Without one, you queue."),
    ("Castle, onsen, lights and buses", "none",
     "None of these can be booked. Buy the Nabana ticket at a convenience store for ¥3,000, and tap Suica on the bus."),
]


URBAN, CROWN = "35.1518106,136.9083408", "35.1664931,136.8939695"
YUAMI, OWARI = "35.0264693,136.7279166", "35.1336109,136.7769908"
SATO_L = place(SATO, "ChIJ-3atO_maA2ARA8TUvClfW3g")
# Jan 4 hours, prices and rules read on each place's own site on Dec 30 2026.
SOAKS = dict(
    title="Onsen options",
    note="All five use real onsen water. Sato no Yu is in the plan because it's right beside the lights. It's also the only one that fits both the shrine and the lights without rushing. One soak is enough, so pick one.",
    maplabel="Map of the five onsen, Nagoya Station and Atsuta Shrine",
    cards=[
        dict(name="Sato no Yu", ja="なばなの里 里の湯", verdict="In the plan. Nothing changes", photo="ng_bath", map=SATO_L, facts=[
            ("Water", "Real onsen from Nagashima, with outdoor rock baths"),
            ("Jan 4", "Open from 11:00, last entry about 21:30"),
            ("Price", "¥1,300, or ¥300 with the coupon in your Nabana ticket"),
            ("Towels", "Face and bath towels included"),
            ("Tattoos", "Not allowed, even covered"),
            ("Getting there", "Inside Nabana no Sato, off the 15:50 bus"),
            ("Your day", "Soak at 16:30, lights at 17:20, dinner and the 20:33 train as planned")]),
        dict(name="Yuami no Shima", ja="湯あみの島", verdict="The biggest. Keeps the lights, but skips the shrine", photo="ng_yuami", map=place(YUAMI, "ChIJUZsCz4uEA2ARZk1qMwedM7U"), facts=[
            ("Water", "Real onsen, with 17 baths"),
            ("Jan 4", "9:30 to 23:00, last entry 22:00"),
            ("Price", "¥1,900 from 15:00"),
            ("Towels", "Included. A yukata is ¥300 extra after 15:00"),
            ("Tattoos", "Not allowed, stickers included"),
            ("Getting there", "Direct bus from Meitetsu Bus Center, 4F stop 22, ¥1,500. The 14:40 gets in at 15:35"),
            ("Your day", "Meet at Nagoya Station at 14:00 instead. About an hour in the baths, then the 16:50 bus to Nabana, ¥600, in at 17:05 just before the lights. Dinner and the 20:33 train stay")]),
        dict(name="Urban Quar", ja="天然温泉アーバンクア", verdict="In the city. Fits if you meet at 13:00", photo="ng_kanayama", map=place(URBAN, "ChIJ7xAGT7FwA2ARg6qfjO7YVag"), facts=[
            ("Water", "Real onsen from 800 m down, in the city"),
            ("Jan 4", "6:00 to 1:30, confirmed on its New Year notice"),
            ("Price", "¥1,400 for three hours"),
            ("Towels", "Included, with room wear"),
            ("Tattoos", "Not allowed"),
            ("Getting there", "From the shrine, Jingu-mae 14:01 → Kanayama 14:04, Meitetsu, ¥180. Then the free shuttle at 14:20 from subway exit 6"),
            ("Your day", "Soak until 15:25, shuttle 15:30, Kanayama 15:46 → Meitetsu Nagoya 15:50, bus 16:20. You reach Nabana at about 16:55, just before the lights. Dinner and the 20:33 train stay")]),
        dict(name="Nagoya Crown Hotel", ja="三蔵の湯", verdict="Keeps the shrine and the lights, but tight", photo="ng_fushimi", map=place(CROWN, "ChIJ298XSWJ3A2ARmYFv6RwNb2E"), facts=[
            ("Water", "Real onsen from the hotel's own spring, 630 m down"),
            ("Jan 4", "Usually 15:00 to 20:00 for day visitors. New Year not confirmed, so call first"),
            ("Price", "¥1,500, New Year price not confirmed"),
            ("Towels", "Face and bath towels included"),
            ("Tattoos", "Not allowed"),
            ("Getting there", "Subway from Nagoya to Fushimi, 2 minutes, ¥210, then 5 minutes on foot"),
            ("Your day", "After the 15:15 train from the shrine. About 40 minutes in the water, then the 16:50 bus, in at 17:25. Lights, dinner and the 20:33 train stay, with little slack")]),
        dict(name="Owari Onsen Tokai Center", ja="尾張温泉東海センター", verdict="Cheapest. Replaces the lights", photo="ng_owari", map=place(OWARI, "ChIJiZRICkicA2ARdNO7-axHeaE"), facts=[
            ("Water", "Real onsen, straight from the spring all the time"),
            ("Jan 4", "Listed as 13:00 to 23:00 all year, with no New Year notice"),
            ("Price", "¥750, or ¥900 if the holiday price applies"),
            ("Towels", "Extra, about ¥270 for a bath towel. Bring your own"),
            ("Tattoos", "No rule posted, so ask"),
            ("Getting there", "Kintetsu Nagoya to Kintetsu Kanie, about 8 minutes, ¥300, then about 7 minutes by taxi"),
            ("Your day", "Goes well after the shrine. No lights and no Nabana ticket. Dinner and the 20:33 train are easy")]),
    ],
    pins=[["1", "Sato no Yu + lights", 35.0806813, 136.7043514], ["2", "Yuami no Shima", 35.0264693, 136.7279166],
          ["3", "Urban Quar", 35.1518106, 136.9083408], ["4", "Crown Hotel", 35.1664931, 136.8939695],
          ["5", "Owari Onsen", 35.1336109, 136.7769908], ["N", "Nagoya Station", 35.170694, 136.881637],
          ["A", "Atsuta Shrine", 35.1266916, 136.9086904]],
)
WEATHER = dict(
    title="Weather on Jan 4",
    lead="Dry, calm and cold, so nothing in the plan changes. Little wind is good for the reflections at the lights.",
    cols=["Nagoya", "Nabana no Sato (Kuwana)"],
    rows=[("Sky", "Sunny with some cloud", "Sunny"),
          ("High / low", "8°C / 0°C", "9°C / 0°C"),
          ("Rain", "20%", "10%"),
          ("Wind", "Light, 1 m/s", "Light, 2 m/s from the west"),
          ("After dark", "Sunset 16:53", "About 6°C at 18:00, going by the Dec 30 forecast")],
    wear_title="Wear:", wear="a warm coat, gloves and warm socks. You're outside at the castle and the shrine, and again for over an hour after a hot bath, so dry your hair and put on a hat.",
    source="Forecast by tenki.jp, issued Dec 31 at 1:00. It's four days out, so look again on Jan 3.",
    links=[("Nagoya forecast", "https://tenki.jp/forecast/5/26/5110/23100/10days.html"), ("Kuwana forecast", "https://tenki.jp/forecast/5/27/5310/24205/10days.html")],
)


def apply(trips, stop_map, legs):
    for key, f, cap in (("ng_hero", "Nabana_no_Sato_(Winter_Illumination),_Kuwana,_Mie,_Japan,_HDR,_panorama,_night_shoot_-_panoramio.jpg", "Nabana no Sato's winter lights in an earlier season, March 2013"),
                        ("ng_castlebig", "180330_Tenshu_and_Honmaru_Goten_of_Nagoya_castle.jpg", "Nagoya Castle's keep and Honmaru Palace, March 2018"),
                        ("ng_railbig", "SCMaglev_and_Railway_Park_in_Aichi_Prefecture.jpg", "The SCMaglev and Railway Park, November 2017"),
                        ("ng_atsutabig", "Atsuta_Shrine.jpg", "Atsuta Shrine, April 2019"),
                        ("ng_steelbig", "Steel_Dragon_2000.JPG", "Steel Dragon 2000 at Nagashima Spa Land, August 2015"),
                        ("ng_trainbig", "Shinkansen_N700S_series_photographed_at_Higashi-Tagonoura_with_Mount_Fuji_in_the_background,_10_April_2023.jpg", "An N700S Shinkansen passing Mt. Fuji, April 2023")):
        big = _entry(f, cap)
        big["src"] = big["src"].replace("/500px-", "/960px-")
        IMG[key] = big
    for k, v in L.items():
        legs[(S, k)] = v
    stop_map[S] = {k: v[0] for k, v in SHOTS.items()}
    FOOD[S] = ["ng_zoni", "ng_kishimen", "ng_kiyome", "ng_fish", "ng_tuna", "ng_ebi", "ng_hitsu2", "ng_tenmusu", "ng_sashimi", "ng_soba", "ng_hitsu"]
    trips.append(dict(
        slug=S, soaks=SOAKS, weatherbox=WEATHER, order=7.5, name="Nagoya", ja="名古屋", date="Mon Jan 4", backup="", kind="Day trip",
        tagline="A 9 AM start, New Year games at Nagoya Castle on your own, then Atsuta Shrine together, an onsen and a park full of lights.",
        hero="ng_hero", gallery=["ng_castlebig", "ng_atsutabig", "ng_railbig", "ng_trainbig"], shots=SHOTS, phototips=TIPS, timeline=STEPS,
        highlights=["Solo morning at Nagoya Castle's winter festival", "Atsuta Shrine together, then onsen and lights", "Four dinners to pick from, eel included"],
        budget="¥33,700 to ¥38,700", leave="9:06 from Myogadani", home="22:33 at Myogadani",
        checked="Dec 31, 2026",
        foot_note="Trains, opening days and prices were checked on Dec 30 and 31, 2026, for Jan 4. Check your train app and each place's own page on the day.",
        plan_note="Trains are for Mon Jan 4, read on Yahoo! Transit on Dec 30 and 31. The Nabana bus runs its holiday timetable that day. Walking times are estimates.",
        why_title="How the day works",
        why=("You ride out together, split up at Nagoya Station at 11:15, and meet again at 14:00 at Jingu-mae, the shrine's own station. "
             "You go there straight from the castle, so nobody backtracks. There's a later train or bus behind every tight spot."),
        events=[
            "Nagoya Castle's winter festival runs Jan 2 to 11, with New Year games, street performers and festival food.",
            "Nabana no Sato's lights run until May 31, 2027. It closes on Jan 6 and 7, so Jan 4 is safe.",
            "Atsuta Shrine is still in its New Year season. Hatsu-Ebisu (初えびす), the luck-in-business festival, starts there at midnight that night.",
        ],
        plans=[
            dict(title="Alternative: roller coasters at Nagashima Spa Land", id="coasters", nav="Coasters", open=True, photo="ng_steelbig",
                 lead="Swap the whole afternoon for one of Japan's biggest coaster parks. It takes the place of Atsuta Shrine and the onsen, and the lights still fit after it. Open 9:30 to 17:00 on Jan 4, last entry 16:00. About ¥3,800 more per person than the main plan.", steps=[
                ("13:55", "Meet at Nana-chan, Nagoya Station", "The 6 m tall white mannequin in front of Meitetsu, right below the bus center. From the castle, Nagoyajo 13:29 or 13:39 gets you there in time.", NANA_L),
                ("14:10", "Bus to Nagashima Spa Land", "In at 15:05, ¥1,500, from the bus center's 4F, stop 22. No bookings and no standing. The next one is 14:40, in at 15:35.", SPALAND_L),
                ("15:05", "Ride until 17:00", "The after-15:00 pass covers entry and rides, ¥4,200, sold at the ticket window. Go for Steel Dragon 2000 first."),
                ("", "Steel Dragon 2000", "97 m high, 2,479 m long, 153 km/h. You need to be 140 to 185 cm tall."),
                ("", "Hakugei 白鯨", "A wood and steel coaster with an 80° drop and a full roll, 107 km/h. From 130 cm."),
                ("", "Acrobat アクロバット", "You fly face down, 43 m up, 90 km/h. 135 to 198 cm."),
                ("", "Arashi 嵐", "The seats spin on their own while your feet hang free. From 120 cm."),
                ("17:20", "Bus to Nabana no Sato", "In at 17:35, ¥600, for the lights. Not into lights? Direct buses run back to Nagoya for ¥1,500, and you save the ¥3,000 ticket. Check their times at the stop."),
                ("18:50", "Bus back to Nagoya", "In at 19:30, for a quick dinner and the 20:33."),
                ("", "If you meet at 13:00", "The 13:30 bus gets in at 14:25, for two and a half hours of rides. The full pass is then ¥6,000."),
                ("", "Before you go", "Dress warmly, because it's cold at the top. Coasters can stop in strong wind, and each one pauses for checks. No ride closures are listed for Jan 4, so look at the park's own page that morning."),
            ]),
            dict(title="If you meet at 13:00 instead", steps=[
                ("", "Same place, more time", "Leave the castle about an hour earlier and see the shrine from about 13:00, with a sit-down mochi and matcha after. Then Jingu-mae 14:42 → Meitetsu Nagoya 14:51 and the 15:20 bus, in at 15:55, for a longer soak before the lights.", KIYO_L),
                ("", "Or both play at the castle", "Meet at the castle's East Gate at about 13:20, 10 minutes by subway from Nagoya Station. Leave by 14:00, and keep the shrine short for the 15:50 bus.", CASTLE_L),
                ("", "Capybaras and meerkats instead of the shrine", "AniTouch Minato Aquls is an indoor zoo where you can touch the animals, ¥1,200 to ¥1,500. JR Nagoya 13:12 → Kanayama 13:16, then subway 13:26 → Minatokuyakusho 13:34, ¥420. Then the same 15:50 bus. Jan 4 hours aren't confirmed.", ANI_L),
            ]),
            dict(title="Another idea for the solo morning", steps=[
                ("", "SCMaglev and Railway Park", "Real Shinkansen and a maglev to walk around, ¥1,200, open 10:00 to 17:30. Aonami Line, Nagoya 11:30 → Kinjo-futo 11:54, back 13:14 → 13:37, ¥360 each way. Ekiben for lunch. You get about 75 minutes, most people want three hours, and you reach Jingu-mae just after 14:00.", RAIL_L),
            ]),
            dict(title="If you want to change the day", steps=[
                ("", "Running late at 14:00", "Skip the mochi. If you miss the 15:50 bus, the 16:20 gets in at 16:55, just before the lights, and the soak comes after them or drops out."),
                ("", "Rain", "Honmaru Palace, the Begonia Garden and the onsen are indoors, and the lights stay on. Island Fuji stops in bad weather."),
                ("", "Home earlier", "Skip the sit-down dinner, buy tenmusu at the station and take the 20:09 or 20:20, which reach Tokyo at 21:45 and 21:57."),
                ("", "Bus or local trains", "The 9:30 bus from Tokyo Station reaches Nagoya at 14:45, about ¥5,000 to ¥5,800 each way. Local trains are ¥6,490 and arrive at 15:43. Both cost you the castle and the shrine."),
                ("", "A different onsen", "See Onsen options below. Yuami no Shima is the biggest, but it takes the shrine's place."),
            ]),
        ],
        budget_lines=[
            ("Shinkansen, both ways", "¥23,000"),
            ("Trains in Tokyo and Nagoya", "¥1,266"),
            ("Nagoya Castle", "¥1,000"),
            ("Bus to Nabana and back", "¥2,600"),
            ("Nabana ticket, with a ¥1,000 coupon", "¥3,000"),
            ("Onsen, after the coupon", "¥300"),
            ("Light lunch at the castle", "about ¥1,000, prices not posted"),
            ("Kiyome mochi to go", "about ¥500, not confirmed"),
            ("Dinner", "¥1,000 to ¥6,000"),
        ],
        sights=[
            ("Nagoya Castle", "9:00 to 16:30, palace last entry 16:00", "¥1,000"),
            ("Atsuta Shrine", "Open all day", "Free"),
            ("Kusanagi Hall (optional)", "9:00 to 16:30", "¥500"),
            ("Nabana no Sato", "10:00 to 22:00 on Jan 4", "¥3,000 in advance, ¥3,200 at the gate"),
            ("Sato no Yu onsen", "From 11:00, last entry about 21:30", "¥1,300"),
            ("SCMaglev and Railway Park (other idea)", "10:00 to 17:30", "¥1,200"),
            ("Nagashima Spa Land (alternative)", "9:30 to 17:00, last entry 16:00", "¥4,200 after 15:00, ¥6,000 before"),
            ("Closed that day", "Tokugawa Art Museum, Toyota museum. Higashiyama Zoo isn't confirmed", "Not in the plan"),
        ],
        food=[
            ("Light lunch: Shachi Shokudo", "鯱食堂", "Inside Nagoya Castle, at the festival", "Rice cake soup, grilled mochi and sweet amazake.", "9:00 to 16:30 during the festival", CASTLE_L),
            ("Light lunch: castle noodle hall", "麺類食堂", "Inside Nagoya Castle", "Kishimen, Nagoya's flat noodles.", "Normally 10:00 to 16:00 last order. New Year hours not posted", CASTLE_L),
            ("Kiyome mochi", "きよめ餅総本家", "By Jingu-mae station", "The shrine's own rice cake, to go. The tea room inside serves it with matcha.", "9:00 to 18:00. New Year hours not posted", KIYO_L),
            ("Dinner: Suzunami", "鈴波 エスカ店", "Esca mall, Nagoya Station", "Grilled fish set meals, marinated in sweet sake lees, a Nagoya favourite. About ¥2,000 to ¥3,000.", "16:30 to 21:00 last order. Closes for New Year, dates not confirmed", SUZU_L),
            ("Dinner: Maguro-goya", "鮪小屋本店 エスカ店", "Esca mall, Nagoya Station", "Tuna bowls, fried tuna and tuna set meals, about ¥1,000 to ¥2,000.", "Listed as 11:00 to 21:30. New Year hours not posted", MAGU_L),
            ("Dinner: Maruha Shokudo", "まるは食堂 JR名古屋駅店", "JR Nagoya Station, by the Hirokoji exit", "Jumbo fried prawns, or a set with sashimi, about ¥2,000 to ¥2,300.", "Last order 20:30 on Jan 4", MARU_L),
            ("Dinner: Hitsumabushi Bincho", "ひつまぶし 名古屋備長 エスカ店", "Esca mall, Nagoya Station", "Hitsumabushi, eel over rice eaten three ways, about ¥3,000 to ¥6,000.", "Last order about 21:00. Jan 4 hours not confirmed", BINCHO_L),
            ("Senju tenmusu, for the train", "天むす 千寿 エスカ", "Esca mall, Nagoya Station", "Small rice balls with a prawn tempura inside, if you skip the sit-down dinner.", "Listed as 10:00 to 20:30", "天むす 千寿 エスカ 名古屋"),
            ("Bigger lunch by the shrine: Matsushima", "松島", "South of the shrine, near Atsuta Jingu Temma-cho station", "Sashimi and tempura set meals, about ¥1,000 to ¥2,000.", "Mondays 11:00 to 13:40. New Year hours not posted", MATSU_L),
            ("Bigger lunch by the shrine: Naoto", "手打ちそば天ぷら 那央人", "By the shrine's south side", "Handmade soba with seafood tempura, about ¥1,000 to ¥2,000. Bring cash.", "Lunch from 11:00, be there by 13:00. Closed Thursdays. New Year hours not posted", NAO_L),
            ("Bigger lunch by the shrine: Horaiken", "あつた蓬莱軒 神宮店", "Outside the shrine's south gate", "Hitsumabushi, ¥4,950. Waits of 1 to 2 hours are normal, so it means skipping the castle.", "11:00 to 19:00 last order on Jan 4", HORAI_L),
        ],
        watch=[
            "You can't sit on a Nozomi without a reservation that day. An unreserved ticket only lets you stand by the doors.",
            "Jingu-mae station can hold people back when the shrine is busy. Leave the shrine by 14:55.",
            "The Nabana bus takes no standing passengers. If it's full, you wait for the next one.",
            "The castle's main keep is closed to visitors. The palace, the turret and the festival are what you go for.",
            "Sato no Yu doesn't allow tattoos.",
            "Carry some cash for the festival. Island Fuji is cash only too.",
        ],
        weather="Sunny with some cloud and dry, 8°C at most, and about 6°C at the lights. The full forecast is at the top of the page. Nabana is open ground and cold after dark, so bring gloves and a hat for after the bath.",
    ))
