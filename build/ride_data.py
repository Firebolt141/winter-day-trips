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
