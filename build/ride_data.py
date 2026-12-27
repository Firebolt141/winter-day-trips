# -*- coding: utf-8 -*-
# Trains, buses and points for each upcoming trip. Platforms come from the operators' own timetables or
# from station platform guides; anything not confirmed says so on the page.
from rides import RIDES, POINTS, SLUGS, ride

MYO, HON = ("Myogadani", "茗荷谷"), ("Hongo-sanchome", "本郷三丁目")
OKA, HIRO = ("Ueno-okachimachi", "上野御徒町"), ("Ueno-hirokoji", "上野広小路")
ASA, TASA, NIK = ("Asakusa", "浅草"), ("Tobu Asakusa", "東武浅草"), ("Tobu-Nikko", "東武日光")
MAPS = "https://www.google.com/maps/dir/?api=1&"


def at(r, o, d):
    r["map"] = f"{MAPS}origin={o}&destination={d}&travelmode=transit"
    return r


# ---------------------------------------------------------------- Nikko, Mon Dec 28 (weekday timetables)
N = "nikko"
# The return ticket was switched from the 18:41 (Kegon 52) to the 17:22 (Revaty Kegon 46) on Dec 27.
NIKKO_1722 = True
SLUGS.add(N)
P_NIK, P_CHU, P_SHI, P_TAM = "36.7478955,139.6194787", "36.7391556,139.4996307", "36.75337,139.6040034", "36.7512,139.5915"
RIDES.update({
    (N, "05:39"): [
        ride("M", "5:39", MYO, HON, "5:43", ("Ogikubo-bound", "荻窪行"), "Platform 1", "23", "Then about 10 min to change, partly above ground."),
        ride("E", "5:53", HON, OKA, "5:55", ("For Ryogoku and Daimon", "両国・大門方面"), "Platform 2", "08", "Then follow the Ginza Line signs. The two stations are connected."),
        ride("G", "5:58", HIRO, ASA, "6:05", ("Asakusa-bound", "浅草行"), "Platform 2", "15", "If you miss it, the 6:06 gets in at about 6:13."),
    ],
    (N, "06:30"): [ride("TS", "6:30", TASA, NIK, "8:25", ("Tobu-Nikko-bound", "東武日光行"), "Platform 3", "01", name="Revaty Kegon 1 リバティけごん1号")],
    (N, "09:05"): [at(ride("BUS", "9:05", NIK, ("Chuzenji Onsen", "中禅寺温泉"), "9:50", ("Yumoto Onsen-bound", "湯元温泉行"), "Stop 2A", "2A"), P_NIK, P_CHU)],
    (N, "11:00"): [at(ride("BUS", "11:00", ("Chuzenji Onsen", "中禅寺温泉"), ("Shinkyo", "神橋"), "11:29", ("Nikko Station-bound", "日光駅行"), "Stop 26B", "26B"), P_CHU, P_SHI)],
    (N, "16:06"): [at(ride("BUS", "about 16:06", ("Tamozawa", "日光田母沢御用邸記念公園"), NIK, "16:16", ("Nikko Station-bound", "日光駅行"), "Stop 11", "11"), P_TAM, P_NIK)],
    (N, "18:41"): [ride("TN", "18:41", NIK, TASA, "20:35", ("Asakusa-bound", "浅草行"), "Platform 4, 5 or 6: check the board", "25", name="Kegon 52 けごん52号")],
    (N, "17:22"): [ride("TS", "17:22", NIK, TASA, "19:15", ("Asakusa-bound", "浅草行"), "Platform 4, 5 or 6: check the board", "25", name="Revaty Kegon 46 リバティけごん46号")],
    (N, "19:22"): [
        ride("G", "19:22", ASA, HIRO, "19:29", ("Shibuya-bound", "渋谷行"), "Platform 1", "19", "Trains leave about every 3 minutes, from platform 1 or 2."),
        ride("E", "19:33", OKA, HON, "19:35", ("Tochomae-bound", "都庁前行"), "Platform 1", "09"),
        ride("M", "19:42", HON, MYO, "19:46", ("Ikebukuro-bound", "池袋行"), "Platform 2", "21"),
    ],
    (N, "20:40"): [
        ride("G", "20:40", ASA, HIRO, "20:47", ("Shibuya-bound", "渋谷行"), "Platform 1", "19", "If you miss it, take the 20:43 from platform 2."),
        ride("E", "20:51", OKA, HON, "20:53", ("Tochomae-bound", "都庁前行"), "Platform 1", "09"),
        ride("M", "21:00", HON, MYO, "21:04", ("Ikebukuro-bound", "池袋行"), "Platform 2", "21"),
    ],
})
POINTS.update({(N, k): v for k, v in {
    "05:39": ["At Asakusa, use the Matsuya gate (松屋・隅田公園方面改札), nearest the front of car 6. Tobu's station is right above.",
              "You have about 25 minutes there before the 6:30.",
              "The 5:52 from Myogadani is the last one that works, and it's tight."],
    "06:30": ["Car 6, seat 10A, booked and paid, ¥1,850. Show Tobu's confirmation mail or purchase history on board.",
              "Tap in with your IC card for the ¥1,400 base fare.",
              "The train splits on the way: the rear 3 cars go to Nikko, the front 3 to Aizu-Tajima. So sit in car 6, not just any free seat."],
    "08:25": ["¥2,300 at the tourist center inside Tobu-Nikko station, open from 8:20.",
              "It covers all of today's buses. Two single tickets to the lake and back cost ¥2,500.",
              "Time for the toilet and a hot drink.",
              "Ready early? The 8:45 from the same stop reaches the lake at 9:30."],
    "09:05": ["Get off at stop 26, 中禅寺温泉.", "The road climbs the Irohazaka hairpins."],
    "09:50": [("See", "The shore path west, with Mt. Nantai (男体山) rising on your right."), ("Cost", "Free. No boats in winter."),
              ("Warm up", "Toki Coffee on the way, listed as open from 8:00 on Mondays."),
              ("Photo", "The sun is behind you for Mt. Nantai. Try 24 to 35 mm at f/8 with the shore in front."),
              ("Battery", "Keep the spare in an inside pocket, because the cold drains it.")],
    "10:15": [("See", "The lake on one side and Mt. Nantai on the other, for about 30 minutes."), ("Cost", "Free."),
              ("Instead", "For the mountain across the water, go to Utagahama (歌ヶ浜), 20 minutes' walk from the bus stop the other way. There's time for one of the two."),
              ("Photo", "Shade the lens on the lake side and shoot wide, then turn round for Mt. Nantai at about 70 mm."),
              ("Cold", "A few degrees below zero with wind. Bag the camera before you go indoors, so the lens doesn't fog.")],
    "10:45": ["Back along the shore to the bus stop."],
    "11:00": ["Get off at stop 7, 神橋.", "If you miss it, the 11:20 reaches Shinkyo at 11:49."],
    "11:30": ["It's right by the bridge."],
    "11:35": [("Eat", "Katsu curry (かつカレー) with salad ¥1,670, or plain curry ¥1,100."), ("Open", "Its own site says 9:00 to 17:00, with irregular closing days."),
              ("Backup", "Cafe Restaurant Takumi (匠), about a minute away, for hamburg steak or beef curry. Listed as open from 11:00."), ("Not confirmed", "Year-end hours at either one.")],
    "12:20": ["Back to the bridge."],
    "12:25": [("See", "The red bridge, best from the road bridge beside it."), ("Cost", "Free. Walking on it is ¥300."),
              ("Photo", "50 to 85 mm from the road bridge. Rest on the railing and try 1/4 second for smooth water.")],
    "12:40": ["Uphill on the wide cedar approach."],
    "12:55": [("See", "The big stone torii and the five-storey pagoda, both before the ticket gate."), ("Cost", "Free. You're not going inside."),
              ("Photo", "Hold the camera upright for the pagoda. Expose for the sky and lift the shadows later.")],
    "13:15": ["Along the path lined with stone lanterns."],
    "13:20": [("See", "The shrine grounds and the bronze torii."), ("Next door", "Taiyuin (大猷院): look at its front gate, Niomon (仁王門), from the ticket booth."), ("Cost", "Free."),
              ("Photo", "Lower the exposure by about 2/3 of a stop, so the red paint doesn't wash out.")],
    "13:35": ["The forest path starts beside Futarasan: stone steps up to Gyojado (行者堂), then down the other side.", "Icy steps? Turn back and go straight to Kanmangafuchi."],
    "14:00": [("See", "A quiet shrine deep in the cedars, and a small waterfall by the entrance."), ("Do", "Toss a pebble through the hole in the lucky torii."), ("Cost", "Free."),
              ("Photo", "It's dark under the trees. Open the lens wide and let ISO go to 3200.")],
    "14:20": ["Mostly downhill: back past Futarasan and down the Nishisando approach.", "Cross the river and go in through the Jiunji temple gate."],
    "15:10": [("See", "About 70 stone Jizo in red hats above a lava-rock gorge."), ("Time", "40 minutes, walking one way from the Jiunji gate to Dainichi bridge. Sunset is 16:32."), ("Cost", "Free, always open."),
              ("Photo", "Stand close to the first Jizo and shoot down the row at 85 mm or longer, f/2 to f/2.8. It's shady by now, so keep to 1/125 or faster.")],
    "15:50": ["Carry on along the river path and cross at Dainichi bridge (大日橋).", "Be at the stop by 16:05."],
    "16:06": ["The next one is 10 minutes later and gets in at 16:26.", "Tobu doesn't print a time for this stop, so 16:06 is my estimate."],
    "16:20": [("Eat", "Fried yuba manju (揚げゆばまんじゅう), ¥250, crisp outside with sweet bean paste inside."), ("Open", "Listed as until 17:00, right in front of the station."),
              ("Warm up", "Junia, a retro cafe a minute from the station, listed until 21:00, cash only.")],
    "17:22": ["Car 1, seat 9A, by the window, booked and paid, ¥1,850. Show Tobu's mail from Dec 27 on board.",
              "Tap in with your IC card for the ¥1,400 base fare.", "Be at the station by about 17:10."],
    "19:22": ["You have 7 minutes to change at Asakusa.", "Dinner is at home."],
    "18:41": ["Car 4, seat 1C, booked and paid, ¥1,850.", "Tap in with your IC card for the ¥1,400 base fare.", "It arrives at platform 3 in Asakusa."],
    "20:40": ["You have 5 minutes to change at Asakusa."],
}.items()})


# ---------------------------------------------------------------- Shared by the next four trips
IKE, TOK, SHJ = ("Ikebukuro", "池袋"), ("Tokyo", "東京"), ("Shinjuku", "新宿")
TIKE = ("Tobu Ikebukuro", "東武池袋")
M_IKE, M_OGI = ("Ikebukuro-bound", "池袋行"), ("Ogikubo-bound", "荻窪行")
RECHECK = " Trains, directions and platforms on this page were checked again on Dec 27 against the railways' own timetables and station guides."
FOOT = {s: RECHECK for s in ("ashikaga", "kamakura-enoshima", "nokogiri", "kawagoe")}

# ---------------------------------------------------------------- Ashikaga, Tue Dec 29 (weekday timetables)
S = "ashikaga"
SLUGS.add(S)
AKA, KUKI, TATE, ASHI = ("Akabane", "赤羽"), ("Kuki", "久喜"), ("Tatebayashi", "館林"), ("Ashikagashi", "足利市")
JASH, FLOW, OYA, OKU = ("Ashikaga", "足利"), ("Ashikaga Flower Park", "あしかがフラワーパーク"), ("Oyama", "小山"), ("Oku", "尾久")
RIDES.update({
    (S, "09:21"): [
        ride("M", "9:21", MYO, IKE, "9:26", M_IKE, "Platform 2", "23"),
        ride("JA", "9:30", IKE, AKA, "9:39", ("Kawagoe-bound", "川越行"), "Platform 4", "12", "Only about 4 minutes to change at Ikebukuro. It gets in at platform 8.", name="JR Saikyo Line, commuter rapid 通勤快速"),
        ride("JU", "9:46", AKA, KUKI, "10:26", ("Koganei-bound", "小金井行"), "Platform 4", "04"),
        ride("TI", "10:38", KUKI, TATE, "about 11:07", ("Tatebayashi-bound", "館林行"), "Platform 1 or 2: check the board", "02", name="Tobu Isesaki Line, section semi-express 区間準急"),
        ride("TI", "11:09", TATE, ASHI, "11:26", ("Ota-bound", "太田行"), "Platform 3", "10", "About 2 minutes to change, so sit near a door."),
    ],
    (S, "15:30"): [ride("RYO", "15:43", JASH, FLOW, "15:49", ("Oyama-bound", "小山行"), "Platform 1")],
    (S, "18:47"): [
        ride("RYO", "18:47", FLOW, OYA, "19:23", ("Oyama-bound", "小山行"), "Only one platform", "", "It gets in at platform 8."),
        ride("JU", "19:34", OYA, OKU, "20:44", ("Ueno-bound", "上野行"), "Platform 12 or 13: check the board"),
        ride("JU", "20:48", OKU, TOK, "21:00", ("Ito-bound", "伊東行"), "Platform 1", "03", "It gets in at platform 10.", name="JR Ueno-Tokyo Line"),
        ride("M", "21:09", TOK, MYO, "21:21", M_IKE, "Platform 2", "17"),
    ],
})
POINTS.update({(S, k): v for k, v in {
    "09:21": ["No seat fees on any of these.",
              "Marunouchi Line trains run every few minutes, so an earlier one makes Ikebukuro easier.",
              "Faster: the Tobu Ryomo limited express leaves Kita-Senju (北千住) at 9:53 and reaches Ashikagashi at 11:00, for ¥1,250 more."],
    "11:30": ["Cross the river on Nakabashi's three-arch footbridge (中橋3連アーチ). The road bridge beside it is closed for rebuilding.",
              "The path from the station changed with the works, so follow the signs to 3連アーチ."],
    "12:00": [("Eat", "Watarase Bridge curry (渡良瀬橋カレー), about ¥850: rice shaped like the bridge, with two curries you pick from chicken, keema, beef and pork."),
              ("Open", "Tuesdays 11:00 to 18:30."),
              ("Not confirmed", "Dec 29. It closes over New Year, and two winters ago that began on Dec 30."),
              ("Backup", "Kakita Shokudo (かきた食堂), about 8 minutes' walk west, for katsudon or omelette rice. Tuesday lunch is 11:30 to 14:00.")],
    "15:30": ["Walk to JR Ashikaga (足利), not Tobu's Ashikagashi (足利市).",
              "If you miss it, the next ones are 16:16 and 16:56.", "The park gate is 3 minutes from the station."],
    "18:47": ["Trains from the park run 30 to 60 minutes apart, so aim for this one."],
}.items()})

# ---------------------------------------------------------------- Kamakura and Enoshima, Thu Dec 31 (Saturday and holiday timetables)
# The 8:10 from Shinjuku is the same rapid express as the 8:44 from Sagami-Ono, so no change is needed there.
S = "kamakura-enoshima"
SLUGS.add(S)
FUJ, HASE, KAM, ENO, KAT = ("Fujisawa", "藤沢"), ("Hase", "長谷"), ("Kamakura", "鎌倉"), ("Enoshima", "江ノ島"), ("Katase-Enoshima", "片瀬江ノ島")
RIDES.update({
    (S, "07:35"): [
        ride("M", "7:35", MYO, IKE, "7:40", M_IKE, "Platform 2", "23"),
        ride("JA", "7:45", IKE, SHJ, "7:51", ("Ebina-bound", "海老名行"), "Platform 1", "12", "It gets in at platform 2. Follow the Odakyu Line signs."),
        ride("OH", "8:10", SHJ, FUJ, "9:06", ("Fujisawa-bound", "藤沢行"), "Platform 4 or 5: check the board", "01", name="Odakyu Line, rapid express 快速急行"),
    ],
    (S, "09:20"): [at(ride("EN", "9:20", FUJ, HASE, "about 9:53", ("Kamakura-bound", "鎌倉行"), "Only one track", "01"), "江ノ電藤沢駅", "江ノ電長谷駅")],
    (S, "11:30"): [at(ride("EN", "11:31", HASE, KAM, "11:36", ("Kamakura-bound", "鎌倉行"), "Platform 2", "12"), "江ノ電長谷駅", "江ノ電鎌倉駅")],
    (S, "13:00"): [at(ride("EN", "13:04", KAM, ENO, "about 13:30", ("Fujisawa-bound", "藤沢行"), "Platform 3", "15", "On busy days trains can also leave from platform 5."), "江ノ電鎌倉駅", "江ノ電江ノ島駅")],
    (S, "19:36"): [
        ride("OE", "19:36", KAT, FUJ, "19:43", ("Fujisawa-bound", "藤沢行"), "Platform: check the board", "16", name="Odakyu Enoshima Line, local 各駅停車"),
        ride("OE", "19:56", FUJ, SHJ, "20:54", ("Shinjuku-bound", "新宿行"), "Platform 1", "13", name="Odakyu Line, rapid express 快速急行"),
        ride("JY", "20:59", SHJ, IKE, "about 21:08", ("For Ikebukuro and Ueno", "池袋・上野方面"), "Platform 15", "17"),
        ride("M", "21:15", IKE, MYO, "21:20", ("Ogikubo or Shinjuku-bound", "荻窪・新宿方面"), "Platform 1 or 2: check the board", "25"),
    ],
})
POINTS.update({(S, k): v for k, v in {
    "07:35": ["Buy the Enoshima-Kamakura Freepass (¥1,640) in EMot or at Shinjuku before the 8:10. You have 19 minutes there.",
              "Take the 8:10 for Fujisawa, not the 8:01, which goes to Odawara."],
    "09:20": ["Unlimited rides on the pass, along the coast.", "Trains leave every 14 minutes. The next one is 9:34.",
              "These are Enoden's usual times. I found no notice for Dec 31, so check the board."],
    "11:30": ["Use the Kamakura-side gate at Hase. The two platforms aren't joined inside.", "If you miss it, the next one is 11:45.",
              "Street snacks along Komachi-dori on the way to the shrine."],
    "13:00": ["Then a 15 min walk over the bridge to the island.", "Trains leave every 14 minutes. The next one is 13:18."],
    "19:36": ["Changes at Fujisawa, Shinjuku and Ikebukuro.", "If you miss it, the 19:47 gets you to the 20:15 rapid express at Fujisawa."],
}.items()})

# ---------------------------------------------------------------- Nokogiriyama, Fri Jan 1 (Saturday and holiday timetables)
S = "nokogiri"
SLUGS.add(S)
HCH, MIN, KANA, KIM = ("Hon-Chiba", "本千葉"), ("Kazusa-Minato", "上総湊"), ("Hamakanaya", "浜金谷"), ("Kimitsu", "君津")
RIDES.update({
    (S, "06:34"): [ride("M", "6:34", MYO, TOK, "6:45", M_OGI, "Platform 1", "23")],
    (S, "06:51"): [
        ride("JO", "6:51", TOK, HCH, "7:40", ("Kimitsu-bound", "君津行"), "Sobu underground platform 3", "19", "Stay on past Chiba (千葉)."),
        ride("UCH", "7:53", HCH, MIN, "8:58", ("Kazusa-Minato-bound", "上総湊行"), "Platform 1", "", "It gets in at platform 2."),
        ride("UCH", "9:00", MIN, KANA, "9:10", ("Awa-Kamogawa-bound", "安房鴨川行"), "Platform 1", "", "Only 2 minutes to change, so sit near a door."),
    ],
    (S, "15:08"): [
        ride("UCH", "15:08", KANA, KIM, "15:36", ("Kisarazu-bound", "木更津行"), "Platform 2", "", "It gets in at platform 2."),
        ride("JO", "15:39", KIM, TOK, "17:12", ("Kurihama-bound", "久里浜行"), "Platform 3", "", "It starts here, so you should get a seat.", name="JR Uchibo and Sobu rapid line"),
        ride("M", "17:17", TOK, MYO, "17:28", M_IKE, "Platform 2", "17"),
    ],
})
POINTS.update({(S, k): v for k, v in {
    "06:34": ["You have 6 minutes at Tokyo, and the Sobu platforms are deep underground.",
              "Safer: the 6:28 from Myogadani gives you 6 more minutes.", "After the 6:51, the next train is too late for the 7:53."],
    "06:51": ["No limited express runs on Jan 1, so there are no seat fees."],
    "15:08": ["If you miss it, the next one is 16:01, also bound for Kisarazu.", "The 15:39 gets in at Sobu underground platform 1. If the 17:17 is too tight, the next Marunouchi Line trains follow within minutes."],
}.items()})

# ---------------------------------------------------------------- Kawagoe, Sun Jan 3 (Saturday and holiday timetables)
S = "kawagoe"
SLUGS.add(S)
KAW, KSHI = ("Kawagoe", "川越"), ("Kawagoe-shi", "川越市")
RIDES.update({
    (S, "07:48"): [
        ride("M", "7:48", MYO, IKE, "7:53", M_IKE, "Platform 2", "23"),
        ride("TJ", "8:00", TIKE, KAW, "8:27", ("Ogawamachi-bound", "小川町行"), "Platform 2", "01", name="Tobu Tojo Line, rapid express 快速急行"),
    ],
    (S, "16:08"): [
        ride("TJ", "16:18", KSHI, TIKE, "16:49", ("Ikebukuro-bound", "池袋行"), "Platform 3 or 4: check the board", "22", name="Tobu Tojo Line, Kawagoe Tokkyu 川越特急"),
        ride("M", "16:53", IKE, MYO, "16:58", ("Ogikubo or Shinjuku-bound", "荻窪・新宿方面"), "Platform 1 or 2: check the board", "25"),
    ],
})
POINTS.update({(S, k): v for k, v in {
    "07:48": ["No seat fee."],
    "08:40": ["Tobu's extra Jan 3 buses go to Kitain-mae (喜多院前).", "On foot it's about 20 minutes from Hon-Kawagoe."],
    "16:08": ["First, about 10 minutes on foot from Hon-Kawagoe to Kawagoe-shi station.", "The Kawagoe Tokkyu has no seat fee."],
}.items()})
