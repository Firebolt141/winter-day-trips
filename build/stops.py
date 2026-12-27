# -*- coding: utf-8 -*-
# Photos for each stop and food card. All from Wikimedia Commons, licences checked Dec 13 2026.
import hashlib, urllib.parse, os

LICURL = {
    "CC BY 2.0": "https://creativecommons.org/licenses/by/2.0/",
    "CC BY 2.5": "https://creativecommons.org/licenses/by/2.5/",
    "CC BY 3.0": "https://creativecommons.org/licenses/by/3.0/",
    "CC BY 4.0": "https://creativecommons.org/licenses/by/4.0/",
    "CC BY-SA 2.0": "https://creativecommons.org/licenses/by-sa/2.0/",
    "CC BY-SA 3.0": "https://creativecommons.org/licenses/by-sa/3.0/",
    "CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0/",
    "CC0": "https://creativecommons.org/publicdomain/zero/1.0/",
}

def _lic():
    out = {}
    p = os.path.join(os.path.dirname(__file__), "stops_lic.tsv")
    for line in open(p, encoding="utf-8"):
        f, a, l, w = line.rstrip("\n").split("\t")
        out[f] = (a, l, int(w))
    return out

def _entry(fname, cap):
    a, l, w = LIC[fname]
    h = hashlib.md5(fname.encode("utf-8")).hexdigest()
    q = urllib.parse.quote(fname, safe="")
    if w > 500:
        src = f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/500px-{q}"
    else:
        src = f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}"
    page = "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(fname, safe="(),;'")
    licurl = LICURL.get(l, page)
    return dict(src=src, cap=cap, author=a, lic=l, licurl=licurl, page=page)

LIC = _lic()

# key: (Commons file, caption)
_PH = {
    "lake_ashi": ("260505_Moto-Hakone_Hakone_Japan01s3.jpg", "Lake Ashi from Moto-Hakone"),
    "cedar": ("Old_Tokaido_-03.jpg", "Cedar avenue on the old Tokaido road"),
    "hakone_yumoto": ("Hakone-Yumoto_Station_20180102.jpg", "Hakone-Yumoto station, where the shopping street starts"),
    "soba": ("一般的なざる蕎麦.jpg", "Zaru soba (cold buckwheat noodles)"),
    "tonkatsu": ("\"Amai-Yuwaku\"_Special_Loin_Pork_Cutlet1.jpg", "Japanese katsu cutlet"),
    "yuba": ("Tofu_skin.png", "Yuba (tofu skin)"),
    "yuba2": ("Yuba_by_Abrilon.jpg", "Fresh yuba (tofu skin)"),
    "bread": ("Melonpan_on_the_plastic_bag.jpg", "Japanese bakery bread (melon pan)"),
    "lake_chuzenji": ("Mount_nantai_and_lake_chuzenji.jpg", "Lake Chuzenji with Mt Nantai behind"),
    "rinnoji": ("NikkoRinnoji5390.jpg", "Rinnoji Sanbutsudo hall, Nikko"),
    "futarasan": ("Nikko_Futarasan_Honden_M3325.jpg", "Futarasan Shrine main hall, Nikko"),
    "toshogu_s": ("200801_Nikko_Tosho-gu_Nikko_Japan03s3.jpg", "Nikko Toshogu"),
    "crepe": ("Crepes_dsc07085.jpg", "Crepes"),
    "ashikaga_gakko": ("Ashikaga_School_ac_(1).jpg", "Ashikaga Gakko, Japan's oldest school"),
    "orihime": ("Ashikaga_Orihime-jinja,_Worship_Hall_and_Main_Sanctuary_001.jpg", "Orihime Shrine, Ashikaga"),
    "monaka": ("Kimonaka.jpg", "Monaka (bean-filled wafers)"),
    "potato_yakisoba": ("Yakisoba_with_Potato,_Tochigi_Onsen_Yura_no_Sato.jpg", "Potato yakisoba, a Tochigi local dish"),
    "hasedera": ("HasederaKannondo20120716.jpg", "Hasedera Kannon hall, Kamakura"),
    "komachi": ("Komachi_Street,_Kanagawa_02.jpg", "Komachi-dori, Kamakura"),
    "enoshima": ("EnoshimaAeralPhoto1988JP14.jpg", "Enoshima from the air. Chigogafuchi is the rocky far end"),
    "enoshima_shrine": ("Enoshimajinja_-05.jpg", "Enoshima Shrine"),
    "shirasudon": ("Whitebait_Rice_Bowl_at_Enoshima.jpg", "Shirasu-don (whitebait rice bowl) on Enoshima"),
    "noko_ropeway": ("Nokogiriyama_Ropeway_2013-08-07_(9464463616).jpg", "Nokogiriyama Ropeway"),
    "noko_quarry": ("Remains_of_Nokogiri_Yama_quarry.jpg", "Old stone quarry walls on Mt Nokogiri"),
    "noko_jigoku2": ("Jigoku_nozoki.jpg", "Jigoku-nozoki, the ledge over the quarry"),
    "hyakushaku": ("Hyaku-shaku_Kannon.jpg", "Hyakushaku Kannon, carved into the quarry wall"),
    "noko_daibutsu2": ("Ishidaibutsu_statue_at_the_Nihonji_temple_complex.jpg", "The stone Daibutsu at Nihonji"),
    "kaisendon": ("ブリ丼（氷見魚市場食堂）20240210-P1038574.jpg", "A raw-fish rice bowl (yellowtail donburi)"),
    "onigiri": ("小料理バルさくら_特製おにぎり.jpg", "Onigiri rice balls"),
    "daruma": ("Daruma_doll,_cut_out,_03.jpg", "A daruma doll like those sold at the Kitain market"),
    "ichibangai": ("Kawagoe_Ichibangai1.jpg", "Ichibangai storehouse street, Kawagoe"),
    "kashiya": ("Kashiya_yokocho.jpg", "Kashiya Yokocho candy alley, Kawagoe"),
    "hikawa": ("Kawagoe_Hikawa_Shrine,_Kawagoe_City;_December_2019_(01).jpg", "Kawagoe Hikawa Shrine in December"),
    "yakisoba": ("Yakisoba_-_01.jpg", "Yakisoba (fried noodles)"),
    "kabayaki": ("Unagi1.jpg", "Grilled eel (unagi)"),
    "sweetpotato": ("Ipomoea_batatas_006.JPG", "Sweet potatoes, Kawagoe's famous crop"),
    "daigakuimo": ("Daigaku-imo_002.jpg", "Daigaku-imo (candied sweet potato)"),
    "coffee": ("Latte_and_dark_coffee.jpg", "Coffee"),
    "unidon": ("みなと食堂のウニ丼20200723-P1100187.jpg", "A sea urchin rice bowl (uni-don)"),
    "manazuru_trail": ("Shiosai_Trail_near_Mitsuishi_(Rock).jpg", "The wooded coast path on the Manazuru peninsula"),
    "cape_manazuru": ("Cape_Manazuru_01.jpg", "The rocky shore at Cape Manazuru, with the Mitsuishi rocks offshore"),
    "mitsuishi": ("Mitsuishi_-_Manazuru.jpg", "The Mitsuishi rocks and their sacred rope at sunrise"),
    "rotenburo": ("Yakushi-yu_open-air_bath_01.jpg", "An outdoor rock bath in another onsen town. Not a photo of Tenzan"),
    "kenchin": ("Kenchinjiru_soy_sauce_flavor_2009.JPG", "Kenchin soup, with root vegetables and tofu"),
    "katsucurry": ("Katsu-curry_003.jpg", "Katsu curry"),
    "curryrice": ("Kitamoto_tomato_curry.jpg", "Curry rice (a tomato curry from Saitama)"),
    "katsudon": ("Katsudon_001.jpg", "Katsudon"),
    "ohayashi": ("Forest_in_Manazuru_Peninsula_03.jpg", "A path through the old Ohayashi forest on the Manazuru peninsula"),
    "kanman_jizo": ("Jizo_alley,_Kanmangafuchi_abyss,_Nikko_(2483536474).jpg", "The row of stone Jizo at Kanmangafuchi, Nikko"),
    "takinoo": ("滝尾神社楼門20240713-P1045374.jpg", "The gate of Takinoo Shrine, Nikko, in summer"),
    "nk_lake_feb": ("Lake_Chūzenji_-2月.jpg", "Mt. Nantai across Lake Chuzenji, February 2011"),
    "nk_lake_pano": ("Nikko_winter_panorama_(52786829323).jpg", "The lake and Mt. Nantai on Dec 26, 2022, seen from Chuzenji temple (not on this route)"),
    "nk_lake_shore": ("Lake_Chuzenji_(中禅寺湖)_-_panoramio.jpg", "The lakeside path with snow, December 2007"),
    "nk_terrace1": ("View_of_Lake_Chuzenjiko_from_lakeside_observation_deck_1.JPG", "The view from the terrace on a snowy day, March 2014"),
    "nk_terrace2": ("View_of_Lake_Chuzenjiko_from_lakeside_observation_deck_2.JPG", "Looking along the shore from the terrace, March 2014"),
    "nk_nantai_dec": ("Winter_Mt._Nantai_(52786788410).jpg", "Mt. Nantai behind Chuzenji temple, Dec 26, 2022"),
    "nk_shinkyo_jan24": ("Shinkyo_bridge_of_Nikko_-_January_2024.jpg", "Shinkyo on Jan 3, 2024, with no snow"),
    "nk_shinkyo_jan09": ("Japan_-_Tochigi,_Nikko_Shinkyo_-_january_2009.jpg", "Shinkyo on Jan 2, 2009"),
    "nk_shinkyo_snow": ("Shinkyo,_god_bridge_in_snow_1.jpg", "After snowfall, January 2021"),
    "nk_shinkyo_river": ("Shinkyo_Sacred_Bridge_(11284693104).jpg", "The bridge and the Daiya river, November 2013"),
    "nk_pagoda_dec": ("Nikko_Tosho-gu_pagoda_(52785822967).jpg", "The five-storey pagoda on Dec 26, 2022"),
    "nk_torii_out": ("Nikko_Toshogu_Outer_Torii_M3032.jpg", "The big stone torii at the entrance"),
    "nk_torii_pagoda": ("Toshogu_torii_and_pagoda.jpg", "The torii and the pagoda, April 2011"),
    "nk_futarasan_dec": ("Nikko_Futarasan_shrine_(52786784770).jpg", "Futarasan Shrine on Dec 26, 2022"),
    "nk_forest_dec": ("Nikko's_divine_forest_(52786390731).jpg", "Cedars and a gate in the shrine area, Dec 26, 2022"),
    "nk_futarasan_torii": ("Futarasan_Shrine_(Nikko)_torii.JPG", "The bronze torii, November 2015"),
    "nk_takinoo_jan": ("滝尾神社.jpg", "Takinoo Shrine on Jan 2, 2015"),
    "nk_takinoo_gate": ("Futarasan_Shrine_(Nikko)_Takino-o-jinja_roumon.JPG", "The two-storey gate, November 2015"),
    "nk_takinoo_luck": ("滝尾神社運試しの鳥居20240713-P1045387.jpg", "The lucky torii: toss a pebble through the small hole. July 2024"),
    "nk_takinoo_falls": ("Futarasan_Shrine_(Nikko)_Takino-o-jinja_Shiraito-no-taki.JPG", "Shiraito Falls by the entrance, November 2015"),
    "nk_takinoo_cedars": ("Futarasan_Shrine_(Nikko)_Takino-o-jinja_sanbon-sugi.JPG", "The three sacred cedars, November 2015"),
    "nk_kan_bake": ("Bake-jizo,_Kanmangafuchi_abyss.jpg", "The Jizo row, July 2022"),
    "nk_kan_river": ("Kanmangafuchi_Abyss,_Nikko_(2483530102).jpg", "The river over lava rock, April 2008"),
    "nk_kan_river2": ("Kanmangafuchi_Abyss,_Nikko_(2482729623).jpg", "Old memorial stones by the path, April 2008"),
    "nk_kan_autumn": ("Statues_at_Kanmangafuchi_Abyss_in_Nikko,_Japan.jpg", "Statues in autumn, November 2025"),
    "nk_kan_small": ("Smallest_Jizō,_a_stone_wearing_a_red_hat_and_bib,_Kanmangafuchi_abyss,_Nikko,_2016.jpg", "The smallest Jizo, 2016"),
    "nk_kan_hut": ("Reihikaku,_Kanmangafuchi_abyss.jpg", "The Reihikaku hut above the rapids, July 2022"),
    "manazuru_port": ("Manazuru_port_-_Kanagawa_-_2025_Nov_23_various_02.jpg", "Manazuru port, where Unisei is. Not a photo of the restaurant itself"),
}
PH = {k: _entry(f, c) for k, (f, c) in _PH.items()}

# Photo for each sight or food stop in the timeline, by trip and time.
STOP = {
    "hakone": {"10:15": "hakone_owakudani", "12:20": "lake_ashi", "13:15": "cedar", "13:45": "hakone_torii", "16:00": "hakone_yumoto"},
    "nikko": {"09:40": "nikko_kegon", "10:20": "lake_chuzenji", "11:40": "yuba2", "12:30": "nikko_shinkyo", "12:45": "rinnoji", "13:15": "toshogu_s", "14:45": "futarasan", "16:30": "yuba"},
    "ashikaga": {"12:00": "curryrice", "13:00": "ashikaga_bannaji", "13:45": "ashikaga_gakko", "14:15": "orihime", "15:00": "monaka", "16:00": "ashikaga_flower"},
    "kamakura-enoshima": {"09:45": "kamakura_daibutsu", "10:30": "hasedera", "11:30": "komachi", "12:00": "kamakura_hachimangu", "13:45": "shirasudon", "14:45": "enoshima_shrine", "16:15": "enoshima", "17:00": "enoshima_candle"},
    "manazuru": {"12:30": "manazuru_port", "13:35": "ohayashi", "14:00": "cape_manazuru", "14:15": "mitsuishi", "16:50": "katsucurry", "18:00": "rotenburo"},
    "nokogiri": {"09:30": "noko_ropeway", "09:45": "noko_quarry", "10:00": "noko_jigoku2", "10:45": "hyakushaku", "11:30": "noko_daibutsu2", "12:45": "kaisendon", "14:00": "kanaya"},
    "kawagoe": {"09:00": "daruma", "11:15": "ichibangai", "11:45": "kawagoe_toki", "12:15": "yakisoba", "13:15": "kashiya", "14:15": "hikawa", "15:15": "coffee"},
}

# Photo for each food card, in the same order as the trip's food list.
# A dish photo stands in where no free photo of the restaurant exists.
FOOD = {
    "hakone": ["soba", "tonkatsu", "yuba2", "lake_ashi", "bread"],
    "nikko": ["yuba", "soba", "yuba2", "coffee", "katsucurry"],
    "ashikaga": ["curryrice", "katsudon", "monaka", "potato_yakisoba"],
    "kamakura-enoshima": ["shirasudon", "komachi", "enoshima_shrine"],
    "manazuru": ["unidon", "katsucurry", "cape_manazuru"],
    "nokogiri": ["kaisendon", "kanaya", "onigiri"],
    "kawagoe": ["yakisoba", "soba", "kabayaki", "sweetpotato", "coffee", "daigakuimo"],
}
# Photos that show a place rather than a dish.
PLACE = {"lake_ashi", "komachi", "enoshima_shrine", "kanaya", "cape_manazuru", "manazuru_port", "nk_shinkyo_river"}
