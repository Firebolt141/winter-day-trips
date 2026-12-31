# -*- coding: utf-8 -*-
# Mon Jan 4 2027: Nagoya by Shinkansen, leaving after 9:00. A solo morning at Nagoya Castle's winter festival,
# then three starts after the meet-up (AFTER): the port, Atsuta Shrine or the city, each with drop-down branches, and one shared way home (END).
# No ramen, no arcades, no onsen or lights. Four dinner options, shared by every plan.
# Trains read for this date on Yahoo! Transit on Dec 30 and 31 2026 (JST). Buses from Mie Kotsu.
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
LINES.setdefault("ME", ("ring", "#8a5fa8", "E", "Subway Meiko Line"))
LINES.setdefault("CA", ("sq", "#f77321", "CA", "JR Tokaido Line"))
LINES.setdefault("SD", ("ring", "#c8102e", "S", "Subway Sakura-dori Line"))

# file: (author, licence, width). Read from the Commons API on Dec 30 2026.
stops.LIC.update({
    "Shinkansen_N700S_series_photographed_at_Higashi-Tagonoura_with_Mount_Fuji_in_the_background,_10_April_2023.jpg": ("Takeshi Aida", "CC BY-SA 2.0", 7366),
    "180330_Tenshu_and_Honmaru_Goten_of_Nagoya_castle.jpg": ("名古屋太郎", "CC BY-SA 4.0", 7360),
    "Nagoya_Castle_6.jpg": ("Bariston", "CC BY-SA 4.0", 6048),
    "Yakatabune_painted_on_the_sliding_doors_of_Honmaru_Palace_of_Nagoya_Castle.jpg": ("KKPCW", "CC BY-SA 4.0", 1600),
    "名古屋城本丸御殿.jpg": ("岩田誠治", "CC0", 7559),
    "Zoni_by_atmo_in_Nagoya.jpg": ("atmo", "CC BY 2.0", 3008),
    "きしめん＠名古屋駅.jpg": ("A_CUVE", "CC BY-SA 2.0", 5184),
    "SCMaglev_and_Railway_Park_in_Aichi_Prefecture.jpg": ("Bariston", "CC BY-SA 4.0", 6016),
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
    "Port_of_Nagoya_Public_Aquarium_(Minato-ku,_Nagoya)VLux5_hdsr_o36.jpg": ("Hyppolyte de Saint-Rambert", "CC BY 4.0", 4864),
    "Port_of_Nagoya_Public_Aquarium_(Minato-ku,_Nagoya)VLux5_hdsr_o41.jpg": ("Hyppolyte de Saint-Rambert", "CC BY 4.0", 4864),
    "Port_of_Nagoya_Public_Aquarium_(Minato-ku,_Nagoya)VLux5_hdsr_o29.jpg": ("Hyppolyte de Saint-Rambert", "CC BY 4.0", 4864),
    "Port_of_Nagoya_Public_Aquarium_(Minato-ku,_Nagoya)VLux5_hdsr_d34.jpg": ("Hyppolyte de Saint-Rambert", "CC BY 4.0", 4864),
    "Port_of_Nagoya_Public_Aquarium_(Minato-ku,_Nagoya)VLux5_hdsr_d28.jpg": ("Hyppolyte de Saint-Rambert", "CC BY 4.0", 4864),
    "Port_of_Nagoya_Public_Aquarium_(Minato-ku,_Nagoya)_VLux5_hdsr_07.jpg": ("Hyppolyte de Saint-Rambert", "CC BY 4.0", 4864),
    "Port_of_Nagoya_Public_Aquarium_(Minato-ku,_Nagoya)_VLux5_hdsr_b18.jpg": ("Hyppolyte de Saint-Rambert", "CC BY 4.0", 4864),
    "Port_of_Nagoya_Public_Aquarium_(Minato-ku,_Nagoya)_VLux5_hdsr_s10.jpg": ("Hyppolyte de Saint-Rambert", "CC BY 4.0", 4864),
    "Port_of_Nagoya_Public_Aquarium3.jpg": ("Bariston", "CC BY-SA 4.0", 3936),
    "Port_of_Nagoya_Public_Aquarium1.jpg": ("Bariston", "CC BY-SA 4.0", 3936),
    "Capybara_at_Ichikawa_Zoo,_2009.jpg": ("TANAKA Juuyoh (田中十洋)", "CC BY 2.0", 4839),
    "Baby_capybaras_in_Ito,_Japan.jpg": ("Arizhura", "CC BY-SA 4.0", 6048),
    "AEON_MALL_Nagoya_Noritake_Garden_-_1.jpg": ("KKPCW", "CC BY-SA 4.0", 5184),
    "Geministar_III_at_Cosmo_Planetarium_Shibuya.jpg": ("Syced", "CC0", 4080),
    "Ebi_Fry_003.jpg": ("Ocdp", "CC0", 4288),
    "Fried_Shrimp_Kurofunetei.jpg": ("さえぼー", "CC BY-SA 4.0", 4032),
    "Old_Fuji_Icebreaker_-_Nagoya_Port_-_Japan_(15676645000).jpg": ("Cesar I. Martins", "CC BY 2.0", 5184),
    "Main_cabin_Fuji_Icebreaker_-_Nagoya_Port_-_Japan_(15838197216).jpg": ("Cesar I. Martins", "CC BY 2.0", 5184),
    "Take_a_sleep_into_the_Fuji_Icebreaker_-_Nagoya_Port_-_Japan_(15241707624).jpg": ("Cesar I. Martins", "CC BY 2.0", 5184),
    "Its_raining_cats_and_cats_(8294831941).jpg": ("Takashi Hososhima", "CC BY-SA 2.0", 4928),
    "Munchkin_Scottish_fold_cat_perching_at_cat_cafe_in_Shibuya.jpg": ("Grendelkhan", "CC BY-SA 4.0", 4048),
    "Fergus_McCreadie_Trio_Oslo_Jazzfestival_2023_(181344).jpg": ("Tore Sætre", "CC BY-SA 4.0", 6720),
    "Sashimi_of_red_seabream.jpg": ("ノボホショコロトソ", "CC BY 4.0", 4032),
    "Samoyed_dog_two_year_old_female_dllu.jpg": ("Dllu", "CC BY-SA 4.0", 9087),
    "Lulu_-_Samoyed_in_Snow.jpg": ("Johnjptraynor", "CC BY-SA 4.0", 5184),
    "Komeda_coffee_melon_soda_float_-_2023_june_4.jpeg": ("Nesnad", "CC BY 4.0", 4032),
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
    "ng_orca": ("Port_of_Nagoya_Public_Aquarium3.jpg", "The orca training session at the Port of Nagoya Public Aquarium, August 2018"),
    "ng_orca2": ("Port_of_Nagoya_Public_Aquarium_(Minato-ku,_Nagoya)VLux5_hdsr_o36.jpg", "An orca jumping at the aquarium, May 2025"),
    "ng_orca3": ("Port_of_Nagoya_Public_Aquarium_(Minato-ku,_Nagoya)VLux5_hdsr_o41.jpg", "The splash after an orca's jump, May 2025"),
    "ng_orca4": ("Port_of_Nagoya_Public_Aquarium_(Minato-ku,_Nagoya)VLux5_hdsr_o29.jpg", "An orca up close, May 2025"),
    "ng_dolphin": ("Port_of_Nagoya_Public_Aquarium_(Minato-ku,_Nagoya)VLux5_hdsr_d34.jpg", "Dolphins jumping at the aquarium, May 2025"),
    "ng_dolphin2": ("Port_of_Nagoya_Public_Aquarium_(Minato-ku,_Nagoya)VLux5_hdsr_d28.jpg", "The dolphin performance, May 2025"),
    "ng_stadium": ("Port_of_Nagoya_Public_Aquarium_(Minato-ku,_Nagoya)_VLux5_hdsr_07.jpg", "The stadium pool and its big screen, May 2025"),
    "ng_beluga": ("Port_of_Nagoya_Public_Aquarium_(Minato-ku,_Nagoya)_VLux5_hdsr_b18.jpg", "A beluga at the aquarium, May 2025"),
    "ng_sardine": ("Port_of_Nagoya_Public_Aquarium_(Minato-ku,_Nagoya)_VLux5_hdsr_s10.jpg", "The sardine tank, May 2025"),
    "ng_aqua": ("Port_of_Nagoya_Public_Aquarium1.jpg", "The Port of Nagoya Public Aquarium, August 2018"),
    "ng_capy": ("Capybara_at_Ichikawa_Zoo,_2009.jpg", "A capybara at another zoo, 2009. Not a photo of AniTouch"),
    "ng_capy2": ("Baby_capybaras_in_Ito,_Japan.jpg", "Baby capybaras in Ito, November 2025. Not a photo of AniTouch"),
    "ng_noritake": ("AEON_MALL_Nagoya_Noritake_Garden_-_1.jpg", "The mall with the planetarium inside, November 2021"),
    "ng_projector": ("Geministar_III_at_Cosmo_Planetarium_Shibuya.jpg", "A planetarium projector in Tokyo, April 2023. Not a photo of this one"),
    "ng_ebi": ("Ebi_Fry_003.jpg", "Ebi fry, breaded fried prawns"),
    "ng_fuji": ("Old_Fuji_Icebreaker_-_Nagoya_Port_-_Japan_(15676645000).jpg", "The icebreaker Fuji at the port, July 2014"),
    "ng_fuji2": ("Main_cabin_Fuji_Icebreaker_-_Nagoya_Port_-_Japan_(15838197216).jpg", "On the bridge of the Fuji, July 2014"),
    "ng_fuji3": ("Take_a_sleep_into_the_Fuji_Icebreaker_-_Nagoya_Port_-_Japan_(15241707624).jpg", "The crew's bunks on the Fuji, July 2014"),
    "ng_cats": ("Its_raining_cats_and_cats_(8294831941).jpg", "A cat café in Tokyo, December 2012. Not a photo of MOCHA Sakae"),
    "ng_cats2": ("Munchkin_Scottish_fold_cat_perching_at_cat_cafe_in_Shibuya.jpg", "A cat café in Shibuya, April 2018. Not a photo of MOCHA Sakae"),
    "ng_jazz": ("Fergus_McCreadie_Trio_Oslo_Jazzfestival_2023_(181344).jpg", "A jazz trio in Oslo, August 2023. Not a photo of Swing"),
    "ng_tai": ("Sashimi_of_red_seabream.jpg", "Sea bream sashimi, May 2026"),
    "ng_sam": ("Samoyed_dog_two_year_old_female_dllu.jpg", "A Samoyed, December 2023. Not a dog from Smile Land"),
    "ng_sam2": ("Lulu_-_Samoyed_in_Snow.jpg", "A Samoyed in the snow, January 2016. Not a dog from Smile Land"),
    "ng_soda": ("Komeda_coffee_melon_soda_float_-_2023_june_4.jpeg", "A melon soda float at another café, June 2023"),
    "ng_ebi2": ("Fried_Shrimp_Kurofunetei.jpg", "Fried prawns with tartar sauce, August 2023"),
}.items()})


def place(q, pid):
    return f"https://www.google.com/maps/search/?api=1&query={q}&query_place_id={pid}"


def go(a, b, mode="walking"):
    return f"https://www.google.com/maps/dir/?api=1&origin={a}&destination={b}&travelmode={mode}"


HORAI, HONGU = "35.12227,136.9085645", "35.1266916,136.9086904"
CASTLE, NANA = "35.1835976,136.8977217", "35.1683462,136.8847785"
CASTLE_L = place(CASTLE, "ChIJr9QAED93A2ARfN3Owsq_rmY")
KIYO_L = place("35.1264325,136.9111846", "ChIJUQfmIBp6A2ARpN-FSkIfTvs")
RAIL_L = place("35.0491384,136.8509152", "ChIJ9W5bFM94A2ARkrOUnGq06Ew")
ANI_L = place("35.1085581,136.8828413", "ChIJfUJxu895A2AR7NSAWkYEcHo")
SHRINE_L = place(HONGU, "ChIJh1WR02B7A2ARLkpep5s6axw")
BINCHO_L = place("35.169562,136.8807818", "ChIJGbVJGuZ2A2ARXPTamgPwuV8")
MARU, MBC = "35.1694466,136.8829714", "35.1683722,136.8843556"
AQUA_L = place("35.0905088,136.8784377", "ChIJsyTJ06B5A2ARvt6FJ9xiqaE")
MANTEN_L = place("35.1793153,136.8793823", "ChIJk1c6nM13A2AR_lNrdhMzSXw")
HORAI_L = place(HORAI, "ChIJAQBwxBh6A2ARcxKia4ZEwwI")
MATSU_L = place("35.1203017,136.9092333", "ChIJWbmdbiJ6A2ARhqiLti9TL3E")
NAO_L = place("35.1229618,136.9109921", "ChIJ0zsOahh6A2ARoIBod3qB3cg")
SUZU_L = place("35.1696795,136.8803048", "ChIJGbVJGuZ2A2ARTstde4lrLYE")
MAGU_L = place("35.1693976,136.8804263", "ChIJGbVJGuZ2A2AR5h-lnsgfGMk")
FUJI_L = place("35.0906823,136.8805725", "ChIJGxcnYAp5A2AR817TMEMoYZs")
MOCHA_L = place("35.1627829,136.9075118", "ChIJsZjgKsxwA2ARaKFZfcMjU00")
SWING_L = place("35.1698368,136.9185085", "ChIJhf4_ttxwA2ARJBZZSrGdhaE")
ZAUO_L = place("35.083758,136.934385", "ChIJ8b-myoV7A2ARv-eYz4baf1Q")
SMILE_L = place("35.1600766,136.9021101", "ChIJc1Cx_O53A2ARiqov7pZAMgg")
BONBON_L = place("35.1776462,136.9144127", "ChIJCyGZhSdxA2ARNReoa1rN4qM")
MARU_L = place(MARU, "ChIJAanjZOd2A2ARGVmLD2Rf8j0")

# Before you meet: the shared by every plan.
STEPS = [
    ("09:06", "Myogadani 9:06 → Tokyo 9:19", "茗荷谷→東京", "", "東京駅", "go"),
    ("09:39", "Tokyo 9:39 → Nagoya 11:15", "東京→名古屋", "", "名古屋駅", "go"),
    ("11:32", "Solo: Nagoya 11:32 → Nagoyajo 11:42", "名古屋→名古屋城", "", CASTLE_L, "go"),
    ("11:50", "Solo: Nagoya Castle winter festival", "名古屋城 冬まつり", "", CASTLE_L, "see"),
    ("12:30", "Solo: a light lunch at the castle", "鯱食堂・麺類食堂", "", CASTLE_L, "eat"),
]
L = {"09:06": ("train", "13 min, no change", "¥178"), "09:39": ("train", "1h36", "¥11,500 reserved"), "11:32": ("train", "10 min, 1 change", "¥240")}
HOME_L = {"20:33": ("train", "1h36", "¥11,500 reserved"), "22:21": ("train", "12 min, no change", "¥178")}

MYO, TYO, NGO = ("Myogadani", "茗荷谷"), ("Tokyo", "東京"), ("Nagoya", "名古屋")
SKE, NJO, KNY = ("Sakae", "栄"), ("Nagoyajo", "名古屋城"), ("Kanayama", "金山")
JGM, NKO, MIN, KAM = ("Jingu-mae", "神宮前"), ("Nagoyako", "名古屋港"), ("Minatokuyakusho", "港区役所"), ("Kamejima", "亀島")
KMZ, HHS, TKO, MNG = ("Kamimaezu", "上前津"), ("Hon-Hoshizaki", "本星崎"), ("Takaoka", "高岳"), ("Meitetsu Nagoya", "名鉄名古屋")
HSY = ("Hisaya-odori", "久屋大通")
YAB, SHS = ("Yabacho", "矢場町"), ("Shinsakae-machi", "新栄町")
CCW = ("Counterclockwise, for Sakae and Kanayama", "左回り 栄・金山方面")
NORTH = ("For Kanayama, Sakae and Ozone", "金山・栄・大曽根方面")
THRU = "Subway Meijo and Meiko Lines"


def mp(r, o, d):
    r["map"] = f"https://www.google.com/maps/dir/?api=1&origin={o}&destination={d}&travelmode=transit"
    return r


SLUGS.add(S)
RIDES.update({
    (S, "09:06"): [ride("M", "9:06", MYO, TYO, "9:19", ("Ogikubo-bound", "荻窪行"), "Platform 1", "23", "Six stops.")],
    (S, "09:39"): [ride("SK", "9:39", TYO, NGO, "11:15", ("Hakata-bound", "博多行"), "Platform 17", "", "Arrives on platform 16.", "Nozomi 139 のぞみ139号")],
    (S, "11:32"): [ride("HG", "11:32", NGO, SKE, "11:36", ("Fujigaoka-bound", "藤が丘行"), "Platform 1", "", "Two stops."),
                   ride("MJ", "11:39", SKE, NJO, "11:42", ("Clockwise, for Nagoyajo and Ozone", "右回り 名古屋城・大曽根方面"), "Platform 4", "", "Two stops. Leave by exit 7, then 5 minutes on foot to the East Gate (東門).")],
})
HOME_R = {
    "20:33": [ride("SK", "20:33", NGO, TYO, "22:09", ("Tokyo-bound", "東京行"), "Platform 15", "", "Arrives on platform 18.", "Nozomi 494 のぞみ494号")],
    "22:21": [ride("M", "22:21", TYO, MYO, "22:33", ("Ikebukuro-bound", "池袋行"), "Platform 2", "17", "Six stops.")],
}
POINTS.update({(S, k): v for k, v in {
    "09:06": ["Gives you 20 minutes at Tokyo to reach the Shinkansen and buy a coffee.",
              ("Meeting up", "By the Shinkansen gates at Tokyo at 9:25, or in your seats.")],
    "09:39": ["Mt. Fuji is on the right, about 45 minutes in. Seats D and E are on that side.",
              ("Reserved only", "Every Nozomi is all-reserved until Jan 5, so you need seats before you board."),
              ("Nearby trains", "9:30 gets in at 11:09, 9:45 at 11:23, and 9:48 at 11:25.")],
    "11:32": [("Split up here", "Pick your start before you part, because each one meets in a different place."),
              "You have 17 minutes to find the subway. Follow the yellow Higashiyama Line signs.",
              ("Missed it?", "Trains run every few minutes, and any one going this way works.")],
    "11:50": [("Cost", "¥1,000 to get in. Open 9:00 to 16:30."),
              ("Play", "Shuriken throwing, archery, ball toss, spinning tops and other New Year games, 9:00 to 16:30. Bring some cash."),
              ("Shows", "Street performers in the Nishinomaru area, 10:00 to 16:00."),
              ("See", "Honmaru Palace and its gold painted rooms, and the southwest turret (西南隅櫓), which only opens on special days like this. Last entry 16:00 to 16:15."),
              ("Closed", "The main keep. You see it from outside.")],
    "12:30": [("Shachi Shokudo 鯱食堂", "The festival's own stall: rice cake soup (お雑煮), grilled mochi and sweet amazake. 9:00 to 16:30.", CASTLE_L),
              ("Noodle hall 麺類食堂", "Kishimen, Nagoya's flat noodles, also inside the castle. Normally 10:00 to 16:00 last order, New Year hours not posted.", CASTLE_L),
              ("Keep it light", "Dinner is at about 18:20 and the eel is one of the choices."),
              ("Leave by", "13:10, for the subway to your meeting place.")],
}.items()})
SHOTS = {
    "11:50": ["ng_castle", "ng_palace", "ng_palace2", "ng_castle2"],
    "12:30": ["ng_zoni", "ng_kishimen"],
}
TIPS = {"11:50": "Stand southeast of the palace to get its roof and the green-roofed keep in one frame."}

# After you meet: one drop-down per plan, each complete to the train home. Rides and points are keyed by "nagoya-<key>".
DINNER_P = [("Suzunami 鈴波", "Grilled fish set meals, marinated in sweet sake lees, about ¥2,000 to ¥3,000. Last order 21:00. It closes for New Year and I couldn't confirm the dates.", SUZU_L),
            ("Maguro-goya 鮪小屋本店", "Tuna bowls and tuna set meals, about ¥1,000 to ¥2,000. Listed until 21:30, New Year hours not posted.", MAGU_L),
            ("Maruha Shokudo まるは食堂", "Jumbo fried prawns, about ¥2,300 for a set with two, or about ¥2,000 with sashimi. Last order 20:30, and confirmed open.", MARU_L),
            ("Hitsumabushi Bincho ひつまぶし 備長", "Grilled eel over rice, Nagoya's most famous dish, about ¥3,000 to ¥6,000. Last order about 21:00, Jan 4 hours not confirmed.", BINCHO_L),
            ("Where", "Suzunami, Maguro-goya and Bincho are in the Esca mall under the Shinkansen side. Maruha is inside the JR station, by the Hirokoji exit (広小路口)."),
            ("Leave by", "20:20.")]
HOME_P = {"20:33": ["If dinner runs late, the 20:50 reaches Tokyo at 22:24 and the 21:06 at 22:42.",
                    ("No seat?", "Hikari 664 at 20:31 has unreserved cars, ¥10,560, and arrives at 22:18.")],
          "22:21": ["You have 12 minutes to change."]}
DINNER_SH = ["ng_fish", "ng_tuna", "ng_ebi", "ng_hitsu2"]


def dinner(tm):
    return (tm, "Dinner at Nagoya Station, pick one of four", "鈴波・鮪小屋本店・まるは食堂・備長", "", "", "eat")


HOME = [("20:33", "Nagoya 20:33 → Tokyo 22:09", "名古屋→東京", "", "東京駅", "go"),
        ("22:21", "Tokyo 22:21 → Myogadani 22:33", "東京→茗荷谷", "", "茗荷谷駅", "go")]
ANI_P = [("Meet", "Capybaras and ring-tailed lemurs roam a room you walk into, and there are more animals to touch and feed."),
         ("Cost", "¥1,500 at the holiday price, ¥1,200 on normal weekdays. Snacks for the animals are extra."),
         ("Hours", "Normally 10:00 to 19:00, last entry 18:30. Jan 4 isn't posted, so check its page that morning."),
         ("Where", "3rd floor of the Lalaport mall, 2 minutes from the station's exit 2.")]
SHOW_P = [("Show", "BUMP OF CHICKEN and shooting stars, 17:20 to 18:00. An English audio guide is listed."),
          ("Cost", "¥1,600 online or ¥1,800 at the window. Sofa seats for two are ¥4,200 to ¥4,400 a pair."),
          ("Tickets", "On sale now. Online sales stop 15 minutes before the show."),
          ("Where", "3rd floor of the AEON Mall by Noritake Garden, 6 minutes from Kamejima station, exit 2."),
          ("Missed it?", "The next shows are at 18:20 and 19:20.")]
WALKBACK = ("18:00", "Walk back to Nagoya Station", "名古屋駅へ徒歩", "", "https://www.google.com/maps/dir/?api=1&origin=35.1793153,136.8793823&destination=名古屋駅&travelmode=walking", "go")
MANTEN = ("17:20", "Planetarium Manten", "コニカミノルタプラネタリウム 満天NAGOYA", "", MANTEN_L, "see")


def anitouch(tm):
    return (tm, "Capybaras at AniTouch", "アニタッチ みなとアクルス", "", ANI_L, "see")


PORT_STEPS = [
    ("13:24", "Solo: Nagoyajo 13:24 → Nagoyako 13:48", "名古屋城→名古屋港", "", AQUA_L, "go"),
    ("13:32", "From Nagoya Station: 13:32 → Nagoyako 13:59", "名古屋→名古屋港", "", AQUA_L, "go"),
    ("14:00", "Meet at Nagoyako station, exit 3", "名古屋港駅 3番出口で待ち合わせ", "", AQUA_L, "tip"),
    ("14:05", "Port of Nagoya Public Aquarium", "名古屋港水族館", "", AQUA_L, "see"),
    ("14:30", "The orca", "シャチの公開トレーニング", "", "", "see"),
    ("14:45", "Belugas, sea turtles and deep-sea tanks", "ベルーガ・ウミガメ", "", "", "see"),
    ("15:30", "The dolphin performance", "イルカパフォーマンス", "", "", "see"),
]
PORT_L = {"13:24": ("train", "24 min, no change", "¥270"), "13:32": ("train", "27 min, 1 change", "¥270")}
PORT_R = {
    "13:24": [ride("MJ", "13:24", NJO, NKO, "13:48", CCW, "Platform 1", "", "Runs straight through to the port.", THRU)],
    "13:32": [ride("HG", "13:32", NGO, SKE, "13:36", ("Fujigaoka-bound", "藤が丘行"), "Platform 1", "", "Two stops."),
              ride("MJ", "13:39", SKE, NKO, "13:59", ("Counterclockwise, for Nagoyako", "左回り 名古屋港方面"), "Platform 3", "", "Runs straight through to the port.", THRU)],
}
PORT_P = {
    "13:24": [("Missed it?", "Another train goes through to the port, or you change at Kanayama.")],
    "13:32": [("The one to catch", "This is the last comfortable train for the orca, so be free by about 13:25."),
              ("Running late?", "You miss the orca but still catch the dolphins at 15:30.")],
    "14:00": [("Why here", "It's the aquarium's own station, a 5 minute walk away, and the solo train from the castle runs straight to it.")],
    "14:05": [("Cost", "¥2,030. Open until 17:00 on Jan 4, last entry 16:00."),
              ("First", "Go straight up to the stadium, North Building (北館) 3F, for seats.")],
    "14:30": [("What", "A 15 minute public training session with jumps, in the big outdoor stadium."),
              ("Good to know", "One orca lives here now, Rin (リン). The other died in August 2025."),
              ("Splash", "The front rows can get wet, so sit higher up in January."),
              ("Can change", "Sessions can stop for the animals' health or bad weather. Check the day's board.")],
    "14:45": [("Warm up", "All of this is indoors: belugas in the North Building, turtles and the big reef tank in the South Building."),
              ("Look for", "The underwater windows into the orca and dolphin pools.")],
    "15:30": [("What", "BLUE ECHO, 20 minutes of high jumps to music, in the same stadium. Go back up by 15:15.")],
}
PORT_SH = {"14:05": ["ng_aqua", "ng_stadium"], "14:30": ["ng_orca", "ng_orca2", "ng_orca3", "ng_orca4"], "14:45": ["ng_beluga", "ng_sardine"], "15:30": ["ng_dolphin", "ng_dolphin2"]}
PORT_T = {"14:30": "Use a fast shutter, 1/1000 s or quicker, and burst mode for the jumps."}

# Three starts. Each start's shared part is shown once, then its branches follow as nested drop-downs, and END closes every plan.
# "home" on a branch (or on a start with no branches) is the line that hands over to END.
# Cat Cafe MOCHA Sakae: 10:00 to 20:00, last entry 19:30, no New Year change posted (its own page, read Dec 31).
CAT_P = [("What", "A big room of cats to play with or just sit beside. Free drinks are included, and cat treats are ¥550."),
         ("Cost", "¥1,100 for the first 30 minutes, or ¥1,400 on busy days, then ¥220 for every 10 more. An hour is about ¥1,760 to ¥2,060."),
         ("No booking", "You walk in, and there can be a wait. Open 10:00 to 20:00, no New Year change posted."),
         ("Where", "2nd floor, about 1 minute from Yabacho station.")]


def cats(tm):
    return (tm, "Cat Cafe MOCHA, Sakae", "猫カフェMOCHA 名古屋栄店", "", MOCHA_L, "see")


# Zauo: Jan 2 to 4 11:30 to 23:00 (its Gurunavi page). Smile Land: 45-minute New Year ticket ¥3,000 (its TableCheck page). Bonbon: back from Jan 2 (its own notice). Read Dec 31.
ZAUO_P = [("How it works", "You fish in the big tanks inside, then the kitchen turns your catch into sashimi, grilled fish, tempura or sushi. Whatever you land, you pay for."),
          ("Cost", "Most people spend about ¥4,000 to ¥6,000. A reviewer in December 2025 paid ¥220 for a rod and ¥3,850 for a sea bream, so one fish between two is plenty."),
          ("No luck?", "Order from the menu: a five-fish sashimi plate is ¥1,848 and sea bream rice is ¥968."),
          ("Book", "Open 11:30 to 23:00 on Jan 4. Reserve a table online or by phone, because dinner fills up. Cancelling a seat booking the day before or on the day costs ¥2,000 each."),
          ("Where", "About 3 minutes from Hon-Hoshizaki station.")]
ZAUO_SH = ["ng_tai", "ng_sashimi"]
ZAUO_HOME_P = [("At Nagoya Station", "You have about 45 minutes before the Shinkansen, enough for gifts and tenmusu."),
               ("Leave the table by", "19:20.")]
DOG_P = [("What", "About 14 Samoyeds in one big room, plus other giants like a Saint Bernard and Bernese mountain dogs. You sit down and they come to you."),
         ("Cost", "¥3,000 for 45 minutes, the New Year price, tax included."),
         ("Book ahead", "You reserve and pay online, with no refunds and no changes. I couldn't see which slots are left for Jan 4."),
         ("Be on time", "Arrive right at your slot. There's nowhere to wait inside, and 15 minutes late cancels it."),
         ("Where", "2nd floor of Osu Central Square, about 7 minutes from Kamimaezu station.")]
MTL = "Meitetsu Nagoya Line"


def dogs(tm):
    return (tm, "Samoyeds at Smile Land, Osu", "大型犬スマイルランド 大須", "", SMILE_L, "see")


def zauo(tm):
    return (tm, "Catch your own dinner at Zauo", "釣船茶屋 ざうお 星崎店", "", ZAUO_L, "eat")


ZAUO_BACK = ("19:28", "Hon-Hoshizaki 19:28 → Meitetsu Nagoya 19:47", "本星崎→名鉄名古屋", "", "名古屋駅", "go")
ZAUO_RIDE = [ride("NH", "19:28", HHS, MNG, "19:47", ("Inuyama-bound", "犬山行"), "Platform 1", "", "No change.")]
TO_ZAUO = ride("NH", "16:44", KNY, HHS, "17:00", ("Higashi-Okazaki-bound", "東岡崎行"), "Platform 4", "", "A local train, six stops. Expresses don't stop at Hon-Hoshizaki.")
CLOCK = ("Clockwise, for Sakae and Ozone", "右回り 栄・大曽根方面")
YAB_NGO = [ride("MJ", "18:12", YAB, SKE, "18:13", CLOCK, "Platform 2", "", "One stop."),
           ride("HG", "18:16", SKE, NGO, "18:21", ("Takabata-bound", "高畑行"), "Platform 2", "", "Two stops.")]
PENGUIN = ("16:00", "Penguin feeding", "ペンギンのフィーディングタイム", "", "", "see")
PENGUIN_P = [("Where", "South Building (南館) 3F, about 10 minutes long.")]
JGM_KNY = ride("NH", "15:06", JGM, KNY, "15:08", ("Meitetsu Nagoya-bound", "名鉄名古屋行"), "Platform 2", "", "Limited express (特急), one stop. Unreserved cars need no extra ticket.")
ANYTIME = [("Missed it?", "Both lines run every few minutes.")]


def athome(tm):
    return (tm, "Dinner at Nagoya Station, then the 20:33 home")


AFTER = [
    dict(key="port", no="1", title="Start at the port: orca and dolphins", photo="ng_orca",
         what="Then capybaras, the planetarium, a ship and cats, or a dinner you catch.", meet="14:00, Nagoyako station", cost="About ¥3,200 to ¥5,200 each, plus dinner",
         steps=PORT_STEPS, legs=PORT_L, rides=PORT_R, points=PORT_P, shots=PORT_SH, tips=PORT_T,
         next="After the dolphins, pick one",
         branches=[
             dict(key="orca", no="1A", title="Capybaras", photo="ng_capy", what="Animals all afternoon, and an early, long dinner.", cost="About ¥4,400 each, plus dinner",
                  steps=[("16:09", "Nagoyako 16:09 → Minatokuyakusho 16:12", "名古屋港→港区役所", "", ANI_L, "go"),
                         anitouch("16:20"),
                         ("17:36", "Minatokuyakusho 17:36 → Nagoya 17:58", "港区役所→名古屋", "", "名古屋駅", "go")],
                  home=athome("18:15"),
                  legs={"16:09": ("train", "3 min, no change", "¥210"), "17:36": ("train", "22 min, 1 change", "¥420")},
                  rides={"16:09": [ride("ME", "16:09", NKO, MIN, "16:12", NORTH, "Platform 1 or 2", "", "The train starts here.", THRU)],
                         "17:36": [ride("ME", "17:36", MIN, KNY, "17:44", NORTH, "Platform 2", "", "", THRU),
                                   ride("CA", "17:54", KNY, NGO, "17:58", ("Maibara-bound", "米原行"), "Platform 4", "", "Rapid (快速), one stop.")]},
                  points={"16:09": [("Leave the stadium by", "15:55. The next train is a few minutes later if you want to linger.")],
                          "16:20": ANI_P + [("Leave by", "17:30.")],
                          "17:36": [("Stars too?", "Leave at 17:22 instead: Sakae 17:38, change to the 17:43, Kamejima 17:51, ¥270. You make the 18:20 planetarium show, ¥1,600, and have dinner at about 19:20.")]},
                  shots={"16:20": ["ng_capy", "ng_capy2"]}),
             dict(key="stars", no="1B", title="Penguins and the planetarium", photo="ng_projector", what="The full aquarium, then stars from a sofa or a seat.", cost="About ¥4,200 each, plus dinner",
                  steps=[PENGUIN, ("16:23", "Nagoyako 16:23 → Kamejima 16:54", "名古屋港→亀島", "", MANTEN_L, "go"), MANTEN, WALKBACK],
                  home=athome("18:20"),
                  legs={"16:23": ("train", "31 min, 1 change", "¥310"), "18:00": ("walk", "about 12 min", "Free")},
                  rides={"16:23": [ride("ME", "16:23", NKO, SKE, "16:42", NORTH, "Platform 1 or 2", "", "The train starts here.", THRU),
                                   ride("HG", "16:46", SKE, KAM, "16:54", ("Takabata-bound", "高畑行"), "Platform 2", "", "One stop past Nagoya Station.")]},
                  points={"16:00": PENGUIN_P, "16:23": [("Missed it?", "The next few trains still make the 17:20 show.")], "17:20": SHOW_P},
                  shots={"17:20": ["ng_noritake", "ng_projector"]}),
             dict(key="fuji", no="1C", title="The icebreaker Fuji and a cat café", photo="ng_fuji", what="A real Antarctic ship next door, then an hour with cats.", cost="About ¥5,200 each, plus dinner",
                  steps=[("15:55", "The icebreaker Fuji", "南極観測船ふじ", "", FUJI_L, "see"),
                         ("16:44", "Nagoyako 16:44 → Yabacho 17:02", "名古屋港→矢場町", "", MOCHA_L, "go"),
                         cats("17:05"),
                         ("18:12", "Yabacho 18:12 → Nagoya 18:21", "矢場町→名古屋", "", "名古屋駅", "go")],
                  home=athome("18:35"),
                  legs={"16:44": ("train", "18 min, no change", "¥270"), "18:12": ("train", "9 min, 1 change", "¥240")},
                  rides={"16:44": [ride("ME", "16:44", NKO, YAB, "17:02", NORTH, "Platform 1 or 2", "", "The train starts here.", THRU)], "18:12": YAB_NGO},
                  points={"15:55": [("What", "The ship that took Japan's Antarctic teams south from 1965 to 1983. You walk through the engine room, the cabins and the bridge."),
                                    ("Cost", "¥300. Open 9:30 to 17:00 on Jan 4, last entry 16:30."),
                                    ("Find", "The statues of Taro and Jiro, the two sled dogs who survived a year alone in Antarctica."),
                                    ("Where", "Moored beside the aquarium, a few minutes on foot. Leave by 16:35.")],
                          "16:44": [("Missed it?", "Trains leave every few minutes, and you just lose a little cat time.")],
                          "17:05": CAT_P + [("Leave by", "18:05.")], "18:12": ANYTIME},
                  shots={"15:55": ["ng_fuji", "ng_fuji2", "ng_fuji3"], "17:05": ["ng_cats", "ng_cats2"]}),
             dict(key="catchorca", no="1D", title="Penguins and a dinner you catch", photo="ng_tai", what="Sea animals first, then seafood you fish for yourself.", cost="About ¥3,200 each, plus dinner at ¥4,000 to ¥6,000",
                  steps=[PENGUIN, ("16:23", "Nagoyako 16:23 → Hon-Hoshizaki 17:00", "名古屋港→本星崎", "", ZAUO_L, "go"), zauo("17:05"), ZAUO_BACK],
                  home=("20:33", "The Nozomi home. You've already had dinner"),
                  legs={"16:23": ("train", "37 min, 1 change", "¥510"), "19:28": ("train", "19 min, no change", "¥330")},
                  rides={"16:23": [ride("ME", "16:23", NKO, KNY, "16:34", NORTH, "Platform 1 or 2", "", "The train starts here.", THRU), TO_ZAUO], "19:28": ZAUO_RIDE},
                  points={"16:00": PENGUIN_P, "16:23": [("Missed it?", "Take the next local from Kanayama. The restaurant is open all evening.")], "17:05": ZAUO_P, "19:28": ZAUO_HOME_P},
                  shots={"17:05": ZAUO_SH}),
         ]),
    dict(key="shrine", no="2", title="Start at Atsuta Shrine", photo="ng_atsuta",
         what="A calm walk and a sweet. Then capybaras and stars, cats and jazz, or Samoyeds and a dinner you catch.", meet="14:00, Jingu-mae station", cost="About ¥4,700 to ¥7,500 each, plus dinner",
         steps=[
             ("13:29", "Solo: Nagoyajo 13:29 → Jingu-mae 13:49", "名古屋城→神宮前", "", KIYO_L, "go"),
             ("14:00", "Meet at Jingu-mae station, west exit", "神宮前駅 西口で待ち合わせ", "", KIYO_L, "tip"),
             ("14:05", "Atsuta Shrine together", "熱田神宮", "", SHRINE_L, "see"),
             ("14:55", "Kiyome mochi to go", "きよめ餅総本家", "", KIYO_L, "eat")],
         legs={"13:29": ("train", "20 min, 1 change", "¥420")},
         rides={"13:29": [ride("MJ", "13:29", NJO, KNY, "13:40", CCW, "Platform 1", "", "Six stops."),
                          ride("NH", "13:47", KNY, JGM, "13:49", ("Toyohashi-bound", "豊橋行"), "Platform 4", "", "Express (急行), one stop.")]},
         points={
             "13:29": [("Coming from Nagoya Station", "It's one ride: Meitetsu Nagoya 13:41 → Jingu-mae 13:49, platform 4, ¥250."),
                       ("Missed it?", "Both lines run every few minutes.")],
             "14:00": [("Why here", "The shrine's east gate is about 3 minutes away, and it saves going back to Nagoya Station first."),
                       ("Where", "The west exit (西口) is the shrine side. The Kiyome mochi shop is one minute away, if you need a landmark.")],
             "14:05": [("Free", "The grounds are open all day."),
                       ("See", "The main hall at the end of the forest path, the 1,000-year-old camphor tree (大楠), and Nobunaga's wall (信長塀)."),
                       ("How busy", "Guides call Jan 4 calmer than Jan 1 to 3, but it's still New Year season. Nobody publishes waiting times for the day."),
                       ("Long line?", "Pray from the side or skip the line, and be back at the station by 15:00.")],
             "14:55": [("Eat", "The shrine's own sweet: soft rice cake around smooth red bean paste. Buy a few to take with you."),
                       ("Where", "One minute from Jingu-mae station. New Year hours aren't posted.")]},
         shots={"14:05": ["ng_atsuta", "ng_atsuta_dec", "ng_atsuta_jan", "ng_atsuta2"], "14:55": ["ng_kiyome", "ng_kiyome_ny", "ng_kiyome_shop"]},
         next="After the shrine, pick one",
         branches=[
             dict(key="stars2", no="2A", title="Capybaras and the planetarium", photo="ng_capy2", what="Soft animals, then a star show.", cost="About ¥4,700 each, plus dinner",
                  steps=[("15:06", "Jingu-mae 15:06 → Minatokuyakusho 15:24", "神宮前→港区役所", "", ANI_L, "go"),
                         anitouch("15:30"),
                         ("16:26", "Minatokuyakusho 16:26 → Kamejima 16:54", "港区役所→亀島", "", MANTEN_L, "go"),
                         MANTEN, WALKBACK],
                  home=athome("18:20"),
                  legs={"15:06": ("train", "18 min, 1 change", "¥420"), "16:26": ("train", "28 min, 1 change", "¥270"), "18:00": ("walk", "about 12 min", "Free")},
                  rides={"15:06": [JGM_KNY, ride("ME", "15:16", KNY, MIN, "15:24", ("Nagoyako-bound", "名古屋港行"), "Platform 2", "", "")],
                         "16:26": [ride("ME", "16:26", MIN, SKE, "16:42", NORTH, "Platform 2", "", "", THRU),
                                   ride("HG", "16:46", SKE, KAM, "16:54", ("Takabata-bound", "高畑行"), "Platform 2", "", "One stop past Nagoya Station.")]},
                  points={"15:06": [("Missed it?", "Both lines run every few minutes, and you have slack at the other end.")],
                          "15:30": ANI_P + [("Leave by", "16:20.")],
                          "16:26": [("Missed it?", "The next one is at 16:40, and you still make the show.")], "17:20": SHOW_P},
                  shots={"15:30": ["ng_capy2", "ng_capy"], "17:20": ["ng_noritake", "ng_projector"]}),
             dict(key="jazz", no="2B", title="Cats and live jazz", photo="ng_jazz", what="A night out. Home about 15 minutes later than the others.", cost="About ¥7,500 each, plus dinner and drinks",
                  steps=[("15:06", "Jingu-mae 15:06 → Yabacho 15:21", "神宮前→矢場町", "", MOCHA_L, "go"),
                         cats("15:30"),
                         ("16:41", "Yabacho 16:41 → Nagoya 16:51", "矢場町→名古屋", "", "名古屋駅", "go"),
                         ("17:00", "Early dinner at Nagoya Station", "鈴波・鮪小屋本店・まるは食堂・備長", "", "", "eat"),
                         ("18:25", "Nagoya 18:25 → Shinsakae-machi 18:32", "名古屋→新栄町", "", SWING_L, "go"),
                         ("19:00", "Live jazz at Swing, first set", "Jazz Spot Swing", "", SWING_L, "see"),
                         ("20:21", "Shinsakae-machi 20:21 → Nagoya 20:28", "新栄町→名古屋", "", "名古屋駅", "go"),
                         ("20:50", "Nagoya 20:50 → Tokyo 22:24", "名古屋→東京", "", "東京駅", "go"),
                         ("22:37", "Tokyo 22:37 → Myogadani 22:48", "東京→茗荷谷", "", "茗荷谷駅", "go")],
                  legs={"15:06": ("train", "15 min, 1 change", "¥390"), "16:41": ("train", "10 min, 1 change", "¥240"),
                        "18:25": ("train", "7 min, no change", "¥240"), "20:21": ("train", "7 min, no change", "¥240"),
                        "20:50": ("train", "1h34", "¥11,500 reserved"), "22:37": ("train", "11 min, no change", "¥178")},
                  rides={"15:06": [JGM_KNY, ride("MJ", "15:16", KNY, YAB, "15:21", CLOCK, "Platform 3", "", "")],
                         "16:41": [ride("MJ", "16:41", YAB, SKE, "16:42", CLOCK, "Platform 2", "", "One stop."),
                                   ride("HG", "16:46", SKE, NGO, "16:51", ("Takabata-bound", "高畑行"), "Platform 2", "", "Two stops.")],
                         "18:25": [ride("HG", "18:25", NGO, SHS, "18:32", ("Fujigaoka-bound", "藤が丘行"), "Platform 1", "", "Leave by exit 1, then 2 minutes on foot.")],
                         "20:21": [ride("HG", "20:21", SHS, NGO, "20:28", ("Takabata-bound", "高畑行"), "Platform 2", "", "")],
                         "20:50": [ride("SK", "20:50", NGO, TYO, "22:24", ("Tokyo-bound", "東京行"), "Platform 14", "", "Arrives on platform 18.", "Nozomi 196 のぞみ196号")],
                         "22:37": [ride("M", "22:37", TYO, MYO, "22:48", ("Ikebukuro-bound", "池袋行"), "Platform 2", "17", "Six stops.")]},
                  points={"15:06": ANYTIME,
                          "15:30": CAT_P + [("Leave by", "16:35.")],
                          "16:41": [("Shorter cat time?", "Leave earlier and you get a longer dinner.")],
                          "17:00": [("Where", "The same four places as in the shared ending below."),
                                    ("Early dinner", "Suzunami serves from 16:30. The live comes after, so be out by 18:15.")],
                          "18:25": [("Missed it?", "Trains run every few minutes, and doors open well before the first set.")],
                          "19:00": [("Who", "Yuko Kawabata (川鰭祐子) on vocals, with a trio."),
                                    ("Cost", "¥3,850 for the music. Food and drinks are extra."),
                                    ("Confirm first", "A jazz listings site has this show on Jan 4, but I couldn't find it on Swing's own site, and Swing was closed on Jan 4 last season. Call before you count on it."),
                                    ("If it's closed", "Jazz inn LOVELY has a 19:30 show listed that night."),
                                    ("Leave by", "20:12, after the first set. The second starts at 20:30.")],
                          "20:21": [("Running late?", "The 21:06 Nozomi reaches Tokyo at 22:42.")],
                          "20:50": [("Different train", "This plan needs seats on Nozomi 196, not Nozomi 494.")],
                          "22:37": ["You have 13 minutes to change."]},
                  shots={"15:30": ["ng_cats2", "ng_cats"], "19:00": ["ng_jazz"]}),
             dict(key="catch", no="2C", title="Samoyeds and a dinner you catch", photo="ng_sam", what="Fluffy dogs, then you fish for your dinner.", cost="About ¥4,700 each, plus dinner at ¥4,000 to ¥6,000",
                  steps=[("15:06", "Jingu-mae 15:06 → Kamimaezu 15:19", "神宮前→上前津", "", SMILE_L, "go"),
                         dogs("15:30"),
                         ("16:34", "Kamimaezu 16:34 → Hon-Hoshizaki 17:00", "上前津→本星崎", "", ZAUO_L, "go"),
                         zauo("17:05"), ZAUO_BACK],
                  home=("20:33", "The Nozomi home. You've already had dinner"),
                  legs={"15:06": ("train", "13 min, 1 change", "¥390"), "16:34": ("train", "26 min, 1 change", "¥480"), "19:28": ("train", "19 min, no change", "¥330")},
                  rides={"15:06": [JGM_KNY, ride("MJ", "15:16", KNY, KMZ, "15:19", CLOCK, "Platform 3", "", "Two stops.")],
                         "16:34": [ride("MJ", "16:34", KMZ, KNY, "16:37", ("Counterclockwise, for Kanayama", "左回り 金山方面"), "Platform 1", "", "Two stops."), TO_ZAUO],
                         "19:28": ZAUO_RIDE},
                  points={"15:06": [("Missed it?", "Both lines run every few minutes, but your dog slot is fixed.")],
                          "15:30": DOG_P + [("Pick the slot", "The one nearest 15:30. If they're all gone, go straight to Zauo and fish for longer.")],
                          "16:34": [("Missed it?", "Take the next local from Kanayama. The restaurant is open all evening.")],
                          "17:05": ZAUO_P, "19:28": ZAUO_HOME_P},
                  shots={"15:30": ["ng_sam", "ng_sam2"], "17:05": ZAUO_SH}),
         ]),
    dict(key="city", no="3", title="Start in the city: Samoyeds, retro cakes and cats", photo="ng_soda",
         what="One easy indoor plan, all short subway hops.", meet="14:00, Kamimaezu station", cost="About ¥7,000 each, plus dinner",
         steps=[
             ("13:42", "From Nagoya Station: 13:42 → Kamimaezu 13:56", "名古屋→上前津", "", SMILE_L, "go"),
             ("13:44", "Solo: Nagoyajo 13:44 → Kamimaezu 13:51", "名古屋城→上前津", "", SMILE_L, "go"),
             ("14:00", "Meet at Kamimaezu station, platform 1", "上前津駅 1番線ホームで待ち合わせ", "", SMILE_L, "tip"),
             dogs("14:15"),
             ("15:15", "Kamimaezu 15:15 → Takaoka 15:28", "上前津→高岳", "", BONBON_L, "go"),
             ("15:35", "Bonbon, the retro cake shop", "洋菓子・喫茶ボンボン", "", BONBON_L, "eat"),
             ("16:51", "Takaoka 16:51 → Yabacho 16:59", "高岳→矢場町", "", MOCHA_L, "go"),
             cats("17:05"),
             ("18:12", "Yabacho 18:12 → Nagoya 18:21", "矢場町→名古屋", "", "名古屋駅", "go")],
         home=athome("18:35"),
         legs={"13:42": ("train", "14 min, 1 change", "¥240"), "13:44": ("train", "7 min, no change", "¥210"), "15:15": ("train", "13 min, 1 change", "¥210"),
               "16:51": ("train", "8 min, 1 change", "¥210"), "18:12": ("train", "9 min, 1 change", "¥240")},
         rides={
             "13:42": [ride("HG", "13:42", NGO, SKE, "13:46", ("Fujigaoka-bound", "藤が丘行"), "Platform 1", "", "Two stops."),
                       ride("MJ", "13:53", SKE, KMZ, "13:56", ("Counterclockwise, for Kanayama", "左回り 金山方面"), "Platform 3", "", "Two stops.")],
             "13:44": [ride("MJ", "13:44", NJO, KMZ, "13:51", CCW, "Platform 1", "", "Four stops.")],
             "15:15": [ride("MJ", "15:15", KMZ, HSY, "15:20", ("Clockwise, for Sakae and Ozone", "右回り 栄・大曽根方面"), "Platform 2", "", "Three stops."),
                       ride("SD", "15:27", HSY, TKO, "15:28", ("Tokushige-bound", "徳重行"), "Platform 3", "", "One stop. Leave by exit 1.")],
             "16:51": [ride("SD", "16:51", TKO, HSY, "16:52", ("Taiko-dori-bound", "太閤通行"), "Platform 2", "", "One stop."),
                       ride("MJ", "16:56", HSY, YAB, "16:59", CCW, "Platform 1", "", "Two stops.")],
             "18:12": YAB_NGO},
         points={
             "13:42": [("Running late?", "The dog slot is fixed, so aim for this one or earlier.")],
             "13:44": [("More castle time", "This plan lets you stay until about 13:30.")],
             "14:00": [("Why here", "Both of your trains stop at this platform, so you can't miss each other.")],
             "14:15": DOG_P + [("Dogs before cats", "The café asks you not to come straight from another animal café, so this order matters.")],
             "15:15": [("Missed it?", "Both lines run every few minutes.")],
             "15:35": [("What", "A café from 1949 with velvet seats and about 30 kinds of cake."),
                       ("Cost", "Cream soda ¥550, chocolate parfait ¥780, coffee ¥380. The top cake is the Marron. Bring cash, because cards may not work."),
                       ("Hours", "8:00 to 21:00. It's back from its New Year break on Jan 2."),
                       ("Where", "About 5 minutes from Takaoka station, exit 1. There can be a line on busy afternoons."),
                       ("Leave by", "16:40.")],
             "16:51": [("Missed it?", "Both lines run every few minutes.")],
             "17:05": CAT_P + [("Leave by", "18:05."), ("Enough animals?", "Skip the cats and have a longer dinner.")],
             "18:12": [("Missed it?", "Both lines run every few minutes.")]},
         shots={"14:15": ["ng_sam2", "ng_sam"], "15:35": ["ng_soda"], "17:05": ["ng_cats", "ng_cats2"]}, tips={}),
]
END = dict(key="end", title="Dinner and the way home", note="The same for every plan, with two exceptions. If you catch your dinner (1D or 2C), start at the 20:33. The jazz night (2B) has its own dinner time and train.",
           steps=[dinner("18:20")] + HOME, legs=HOME_L, rides=HOME_R, points=dict(HOME_P, **{"18:20": [
               ("When", "From about 18:15 to 18:35, depending on your plan.")] + DINNER_P}),
           shots={"18:20": DINNER_SH})
SEGS = [x for o in AFTER for x in [o] + o.get("branches", [])] + [END]
for o in SEGS:
    k = S + "-" + o["key"]
    SLUGS.add(k)
    RIDES.update({(k, tm): v for tm, v in o["rides"].items()})
    POINTS.update({(k, tm): v for tm, v in o["points"].items()})

BOOK[S] = [
    ("Main plan: reserved Nozomi, both ways", "advisable",
     "¥11,500 each way per person, ¥23,000 for the round trip. Out: Nozomi 139, Tokyo 9:39 to Nagoya 11:15. Back: Nozomi 494, Nagoya 20:33 to Tokyo 22:09, home at 22:33. On Dec 30 at 9:12, JR's seat page showed plenty of seats on both."),
    ("Other option: unreserved Hikari, both ways", "optional",
     "¥10,560 each way per person, ¥21,120 for the round trip, so ¥1,880 less. Out: Hikari 637, Tokyo 9:36 to Nagoya 11:19. Back: Hikari 664, Nagoya 20:31 to Tokyo 22:18, home by about 22:45. No booking: buy the ticket on the day and queue early, because you might stand."),
    ("Planetarium, 17:20 show (plans 1B and 2A)", "optional",
     "¥1,600 each online, or ¥1,800 at the window if seats are left. It was on sale when I checked on Dec 31."),
    ("Live jazz at Swing (plan 2B)", "advisable",
     "¥3,850 each, plus food and drinks. Call Swing to confirm the Jan 4 show and keep two seats. This plan also needs Nozomi 196 at 20:50 instead of Nozomi 494."),
    ("Samoyeds at Smile Land (plans 2C and 3)", "advisable",
     "¥3,000 each for 45 minutes. You have to book and pay online first, and it can't be refunded or moved, so book only once the plan is fixed."),
    ("Dinner at Zauo (plans 1D and 2C)", "advisable",
     "A table for two at 17:00, online or by phone. A seat-only booking costs nothing now, and ¥2,000 each if you cancel the day before or on the day."),
    ("Dinner at Maruha Shokudo (optional)", "optional",
     "Only if you pick Maruha. The JR Nagoya Station shop takes weekday bookings by phone from 17:00. Without one, you queue."),
    ("Castle, aquarium, icebreaker, capybaras and cats", "none",
     "Pay at the door, and tap Suica on trains."),
]


WEATHER = dict(
    title="Weather on Jan 4",
    lead="Dry, calm and cold, so nothing in the plans changes. Little wind is good for the outdoor orca stadium.",
    cols=["Nagoya"],
    rows=[("Sky", "Sunny with some cloud"),
          ("High / low", "8°C / 0°C"),
          ("Rain", "20%"),
          ("Wind", "Light, 1 m/s")],
    wear_title="Wear:", wear="a warm coat, gloves and warm socks. You're outside at the castle, the shrine and the orca stadium.",
    source="Forecast by tenki.jp, issued Dec 31 at 1:00. It's four days out, so look again on Jan 3.",
    links=[("Nagoya forecast", "https://tenki.jp/forecast/5/26/5110/23100/10days.html")],
)


# Every section starts closed. id: (title, the short line shown while closed). None means the title comes from the section itself.
FOLD = {
    "weather": ("Weather on Jan 4", "Sunny with some cloud, 8°C / 0°C, 20% rain"),
    "book": ("Book ahead", "Nozomi seats for every plan. The rest depends on your pick"),
    "how": (None, "Out together, split at 11:15, meet at about 14:00"),
    "events": ("Festivals & events", "The castle's winter festival, and New Year at the shrine"),
    "plan": ("The morning, hour by hour", "9:06 from Myogadani, 9:39 Nozomi, castle and lunch from 11:50"),
    "end": (None, "Dinner from about 18:15, the 20:33 Nozomi, home at 22:33"),
    "earlier": (None, "Orca, capybaras and stars, all in one"),
    "solo": (None, "SCMaglev and Railway Park, ¥1,200"),
    "change": (None, "Rain, an earlier train, or a cheaper way there"),
    "photos": ("More photos", "Castle, shrine, dolphins and Mt. Fuji"),
    "food": ("Where to eat", "Light lunches, dinners, sweets and tenmusu, with maps"),
    "costs": ("Hours & fees", "¥31,000 to ¥40,000 for the day, trains included"),
    "tips": ("Watch out for", "Reserved trains, the orca's last train and hours to confirm"),
    "packing": ("Weather & packing", "Cold and dry. Bring gloves and a hat"),
}


def apply(trips, stop_map, legs):
    for key, f, cap in (("ng_hero", "Port_of_Nagoya_Public_Aquarium3.jpg", "The orca training session at the Port of Nagoya Public Aquarium, August 2018"),
                        ("ng_castlebig", "180330_Tenshu_and_Honmaru_Goten_of_Nagoya_castle.jpg", "Nagoya Castle's keep and Honmaru Palace, March 2018"),
                        ("ng_dolphinbig", "Port_of_Nagoya_Public_Aquarium_(Minato-ku,_Nagoya)VLux5_hdsr_d34.jpg", "Dolphins jumping at the aquarium, May 2025"),
                        ("ng_atsutabig", "Atsuta_Shrine.jpg", "Atsuta Shrine, April 2019"),
                        ("ng_trainbig", "Shinkansen_N700S_series_photographed_at_Higashi-Tagonoura_with_Mount_Fuji_in_the_background,_10_April_2023.jpg", "An N700S Shinkansen passing Mt. Fuji, April 2023")):
        big = _entry(f, cap)
        big["src"] = big["src"].replace("/500px-", "/960px-")
        IMG[key] = big
    for k, v in L.items():
        legs[(S, k)] = v
    for o in SEGS:
        for k, v in o["legs"].items():
            legs[(S + "-" + o["key"], k)] = v
    stop_map[S] = {k: v[0] for k, v in SHOTS.items()}
    FOOD[S] = ["ng_zoni", "ng_kishimen", "ng_kiyome", "ng_fish", "ng_tuna", "ng_ebi", "ng_hitsu2", "ng_tai", "ng_soda", "ng_tenmusu", "ng_sashimi", "ng_soba", "ng_hitsu"]
    trips.append(dict(
        fold=FOLD, slug=S, after=AFTER, after_end=END, weatherbox=WEATHER, order=7.5, name="Nagoya", ja="名古屋", date="Mon Jan 4", backup="", kind="Day trip",
        tagline="A 9 AM start, New Year games at Nagoya Castle on your own, then three places to start once you meet: the orca at the port, Atsuta Shrine, or Samoyeds in the city.",
        hero="ng_hero", gallery=["ng_castlebig", "ng_atsutabig", "ng_dolphinbig", "ng_trainbig"], shots=SHOTS, phototips=TIPS, timeline=STEPS,
        highlights=["Solo morning at Nagoya Castle's winter festival", "Three starts for the afternoon: orca, shrine or Samoyeds", "Four dinners to pick from, eel included, or catch your own"],
        budget="¥31,000 to ¥40,000", leave="9:06 from Myogadani", home="22:33 at Myogadani",
        checked="Dec 31, 2026",
        foot_note="Trains, opening days and prices were checked on Dec 30 and 31, 2026, for Jan 4. Check your train app and each place's own page on the day.",
        plan_note="Trains are for Mon Jan 4, read on Yahoo! Transit on Dec 30 and 31. Walking times are estimates.",
        why_title="How the day works",
        why=("You ride out together, split up at Nagoya Station at 11:15, and meet again at about 14:00. "
             "Where you meet depends on where you start, so choose before you split. Most plans end with dinner at Nagoya Station, two have you catch it yourself, and all but the jazz night take the same train home."),
        after_title="After you meet: pick a start", after_note="Tap a start to see where you meet and what you do first. Then pick what comes next inside it. Costs are for everything after you meet, trains included.",
        events=[
            "Nagoya Castle's winter festival runs Jan 2 to 11, with New Year games, street performers and festival food.",
            "Atsuta Shrine is still in its New Year season. Hatsu-Ebisu (初えびす), the luck-in-business festival, starts there at midnight that night.",
        ],
        plans=[
            dict(fid="earlier", title="If you can meet earlier", steps=[
                ("", "Orca, capybaras and stars, all in one", "Be at Nagoyako station by about 13:15. Dolphins at 13:30, the orca at 14:30, AniTouch from about 15:20 to 16:20, then the 16:26 train and the 17:20 show. Leave Nagoya Station by about 12:45, and the castle by 12:40.", AQUA_L),
            ]),
            dict(fid="solo", title="Another idea for the solo morning", steps=[
                ("", "SCMaglev and Railway Park", "Real Shinkansen and a maglev to walk around, ¥1,200, open 10:00 to 17:30. Aonami Line, Nagoya 11:30 → Kinjo-futo 11:54, back 13:14 → 13:37, ¥360 each way. Ekiben for lunch. You get about 75 minutes, most people want three hours, and you're back at Nagoya Station at 13:37. That suits the shrine start, meeting just after 14:00. It's too late for the orca.", RAIL_L),
            ]),
            dict(fid="change", title="If you want to change the day", steps=[
                ("", "Rain", "Honmaru Palace, the capybaras, the dogs, the cats, the jazz, Zauo, the planetarium and most of the aquarium are indoors. The orca session can stop in bad weather."),
                ("", "Home earlier", "Skip the sit-down dinner, buy tenmusu at the station and take the 20:09 or 20:20, which reach Tokyo at 21:45 and 21:57."),
                ("", "Bus or local trains", "The 9:30 bus from Tokyo Station reaches Nagoya at 14:45, about ¥5,000 to ¥5,800 each way. Local trains are ¥6,490 and arrive at 15:43. Both cost you the castle and most of the afternoon."),
            ]),
        ],
        budget_lines=[
            ("Shinkansen, both ways", "¥23,000"),
            ("Tokyo subway and the subway to the castle", "¥596"),
            ("Nagoya Castle", "¥1,000"),
            ("Light lunch at the castle", "about ¥1,000, prices not posted"),
            ("Your plan after you meet, trains included", "about ¥3,200 to ¥7,500"),
            ("Dinner", "¥1,000 to ¥6,000"),
        ],
        sights=[
            ("Nagoya Castle", "9:00 to 16:30, palace last entry 16:00", "¥1,000"),
            ("Atsuta Shrine", "Open all day", "Free"),
            ("Port of Nagoya Public Aquarium", "9:30 to 17:00 on Jan 4, last entry 16:00", "¥2,030"),
            ("AniTouch Minato Aquls", "Normally 10:00 to 19:00. Jan 4 not posted", "¥1,200 to ¥1,500"),
            ("Planetarium Manten", "Shows at 17:20, 18:20 and 19:20 on Jan 4", "¥1,600 online, ¥1,800 at the window"),
            ("Smile Land, Samoyeds", "10:00 to 20:00 on weekdays. Jan 4 slots not checked", "¥3,000 for 45 minutes"),
            ("Icebreaker Fuji", "9:30 to 17:00 on Jan 4, last entry 16:30", "¥300"),
            ("Cat Cafe MOCHA, Sakae", "10:00 to 20:00, last entry 19:30", "About ¥1,760 to ¥2,060 an hour"),
            ("Jazz at Swing", "First set 19:00, second 20:30. Confirm Jan 4", "¥3,850, plus drinks"),
            ("SCMaglev and Railway Park (other idea)", "10:00 to 17:30", "¥1,200"),
            ("Closed that day", "Higashiyama Zoo, Tokugawa Art Museum, Toyota museum", "Not in the plan"),
        ],
        food=[
            ("Light lunch: Shachi Shokudo", "鯱食堂", "Inside Nagoya Castle, at the festival", "Rice cake soup, grilled mochi and sweet amazake.", "9:00 to 16:30 during the festival", CASTLE_L),
            ("Light lunch: castle noodle hall", "麺類食堂", "Inside Nagoya Castle", "Kishimen, Nagoya's flat noodles.", "Normally 10:00 to 16:00 last order. New Year hours not posted", CASTLE_L),
            ("Kiyome mochi", "きよめ餅総本家", "By Jingu-mae station", "The shrine's own rice cake, to go. The tea room inside serves it with matcha.", "9:00 to 18:00. New Year hours not posted", KIYO_L),
            ("Dinner: Suzunami", "鈴波 エスカ店", "Esca mall, Nagoya Station", "Grilled fish set meals, marinated in sweet sake lees, a Nagoya favourite. About ¥2,000 to ¥3,000.", "16:30 to 21:00 last order. Closes for New Year, dates not confirmed", SUZU_L),
            ("Dinner: Maguro-goya", "鮪小屋本店 エスカ店", "Esca mall, Nagoya Station", "Tuna bowls, fried tuna and tuna set meals, about ¥1,000 to ¥2,000.", "Listed as 11:00 to 21:30. New Year hours not posted", MAGU_L),
            ("Dinner: Maruha Shokudo", "まるは食堂 JR名古屋駅店", "JR Nagoya Station, by the Hirokoji exit", "Jumbo fried prawns, or a set with sashimi, about ¥2,000 to ¥2,300.", "Last order 20:30 on Jan 4", MARU_L),
            ("Dinner: Hitsumabushi Bincho", "ひつまぶし 名古屋備長 エスカ店", "Esca mall, Nagoya Station", "Hitsumabushi, eel over rice eaten three ways, about ¥3,000 to ¥6,000.", "Last order about 21:00. Jan 4 hours not confirmed", BINCHO_L),
            ("Dinner: Zauo, catch your own", "釣船茶屋 ざうお 星崎店", "Hon-Hoshizaki station, south Nagoya", "Fish in the tanks inside, then have your catch as sashimi, grilled, fried or as sushi. About ¥4,000 to ¥6,000. For plans 1D and 2C.", "11:30 to 23:00 on Jan 4, last order 22:00", ZAUO_L),
            ("Retro cakes: Bonbon", "洋菓子・喫茶ボンボン", "Near Takaoka station", "Cream soda, parfaits and about 30 kinds of cake in a 1949 café. About ¥1,000. For plan 3.", "8:00 to 21:00, last order 20:40", BONBON_L),
            ("Senju tenmusu, for the train", "天むす 千寿 エスカ", "Esca mall, Nagoya Station", "Small rice balls with a prawn tempura inside, if you skip the sit-down dinner.", "Listed as 10:00 to 20:30", "天むす 千寿 エスカ 名古屋"),
            ("Bigger lunch by the shrine: Matsushima", "松島", "South of the shrine, near Atsuta Jingu Temma-cho station", "Sashimi and tempura set meals, about ¥1,000 to ¥2,000.", "Mondays 11:00 to 13:40. New Year hours not posted", MATSU_L),
            ("Bigger lunch by the shrine: Naoto", "手打ちそば天ぷら 那央人", "By the shrine's south side", "Handmade soba with seafood tempura, about ¥1,000 to ¥2,000. Bring cash.", "Lunch from 11:00, be there by 13:00. Closed Thursdays. New Year hours not posted", NAO_L),
            ("Bigger lunch by the shrine: Horaiken", "あつた蓬莱軒 神宮店", "Outside the shrine's south gate", "Hitsumabushi, ¥4,950. Waits of 1 to 2 hours are normal, so it means skipping the castle.", "11:00 to 19:00 last order on Jan 4", HORAI_L),
        ],
        watch=[
            "You can't sit on a Nozomi without a reservation that day. An unreserved ticket only lets you stand by the doors.",
            "For the orca, the 13:32 from Nagoya Station is the last comfortable train. Miss it and you only see the dolphins.",
            "AniTouch hasn't posted its Jan 4 hours. Check its page that morning before you pick plan 1A or 2A.",
            "The jazz show isn't confirmed on Swing's own site. Call before you pick plan 2B.",
            "Smile Land is prepaid, with no refunds. Fix the plan first, then book the slot.",
            "Jingu-mae station can hold people back when the shrine is busy. Leave the shrine by 14:55.",
            "The castle's main keep is closed to visitors. The palace, the turret and the festival are what you go for.",
            "Carry some cash for the festival.",
        ],
        weather="Sunny with some cloud and dry, 8°C at most. The full forecast is at the top of the page. The orca stadium is cold in the wind, so bring gloves and a hat.",
    ))
