# -*- coding: utf-8 -*-
# Photos for each stop and food card. All from Wikimedia Commons, licences checked Dec 13 2026.
import hashlib, urllib.parse, os

LICURL = {
    "CC BY 2.0": "https://creativecommons.org/licenses/by/2.0/",
    "CC BY 2.5": "https://creativecommons.org/licenses/by/2.5/",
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
    "mt_takao": ("Mount_Takao_20051023.jpg", "Mt Takao"),
    "hatsuhinode": ("2017_nen_Gantan_Hatsuhinode_20170101.jpg", "A New Year's first sunrise in Japan (not taken on Mt Takao)"),
    "mugitoro": ("Mugitoro_gohan_2.jpg", "Tororo (grated yam), Takao's specialty, here on barley rice"),
    "onigiri": ("小料理バルさくら_特製おにぎり.jpg", "Onigiri rice balls"),
    "yakuoin2": ("Takaosan_Yakuouin_hondo.JPG", "Yakuoin main hall, Mt Takao"),
    "daruma": ("Daruma_doll,_cut_out,_03.jpg", "A daruma doll like those sold at the Kitain market"),
    "ichibangai": ("Kawagoe_Ichibangai1.jpg", "Ichibangai storehouse street, Kawagoe"),
    "kashiya": ("Kashiya_yokocho.jpg", "Kashiya Yokocho candy alley, Kawagoe"),
    "hikawa": ("Kawagoe_Hikawa_Shrine,_Kawagoe_City;_December_2019_(01).jpg", "Kawagoe Hikawa Shrine in December"),
    "yakisoba": ("Yakisoba_-_01.jpg", "Yakisoba (fried noodles)"),
    "kabayaki": ("Unagi1.jpg", "Grilled eel (unagi)"),
    "sweetpotato": ("Ipomoea_batatas_006.JPG", "Sweet potatoes, Kawagoe's famous crop"),
    "daigakuimo": ("Daigaku-imo_002.jpg", "Daigaku-imo (candied sweet potato)"),
    "coffee": ("Latte_and_dark_coffee.jpg", "Coffee"),
}
PH = {k: _entry(f, c) for k, (f, c) in _PH.items()}

# Photo for each sight or food stop in the timeline, by trip and time.
STOP = {
    "hakone": {"10:15": "hakone_owakudani", "12:20": "lake_ashi", "13:15": "cedar", "13:45": "hakone_torii", "16:00": "hakone_yumoto"},
    "nikko": {"09:40": "nikko_kegon", "10:20": "lake_chuzenji", "11:40": "yuba2", "12:30": "nikko_shinkyo", "12:45": "rinnoji", "13:15": "toshogu_s", "14:45": "futarasan", "16:30": "yuba"},
    "ashikaga": {"12:00": "soba", "13:00": "ashikaga_bannaji", "13:45": "ashikaga_gakko", "14:15": "orihime", "15:00": "monaka", "16:00": "ashikaga_flower"},
    "kamakura-enoshima": {"09:45": "kamakura_daibutsu", "10:30": "hasedera", "11:30": "komachi", "12:00": "kamakura_hachimangu", "13:45": "shirasudon", "14:45": "enoshima_shrine", "16:15": "enoshima", "17:00": "enoshima_candle"},
    "takao": {"04:00": "mt_takao", "06:30": "hatsuhinode", "07:15": "takao_yakuoin", "10:00": "mugitoro"},
    "kawagoe": {"09:00": "daruma", "11:15": "ichibangai", "11:45": "kawagoe_toki", "12:15": "yakisoba", "13:15": "kashiya", "14:15": "hikawa", "15:15": "coffee"},
}

# Photo for each food card, in the same order as the trip's food list.
# A dish photo stands in where no free photo of the restaurant exists.
FOOD = {
    "hakone": ["soba", "tonkatsu", "yuba2", "lake_ashi", "bread"],
    "nikko": ["yuba", "yuba2", "yuba", "crepe", "yuba2"],
    "ashikaga": ["soba", "monaka", "potato_yakisoba", "tonkatsu", "soba"],
    "kamakura-enoshima": ["shirasudon", "komachi", "enoshima_shrine"],
    "takao": ["mugitoro", "yakuoin2", "onigiri"],
    "kawagoe": ["yakisoba", "soba", "kabayaki", "sweetpotato", "coffee", "daigakuimo"],
}
# Photos that show a place rather than a dish.
PLACE = {"lake_ashi", "komachi", "enoshima_shrine", "yakuoin2"}
