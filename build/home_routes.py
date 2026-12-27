# -*- coding: utf-8 -*-
# Door-to-door times from and back to Myogadani (茗荷谷, Marunouchi line).
# Train times checked on Jorudan on Dec 22, 2026 for each trip's own date.
# Applied on top of data.TRIPS, stops.STOP and gen.LEGS at build time.

CHECKED_HOME = "Dec 22, 2026"

# Per trip: leave/home/budget/budget_lines/watch replacements, plus timeline edits.
# Timeline edits: "replace" maps old time -> new step (or None to drop), "add" lists extra steps.
G = "go"

EDITS = {
"hakone": dict(
    leave="6:18 from Myogadani", home="19:44 at Myogadani", budget="about ¥11,500",
    budget_lines=[
        ("Hakone Freepass, 2-day, bought in EMot (covers Odakyu from Shinjuku and everything in Hakone)", "¥7,100"),
        ("Myogadani to Shinjuku and back (Metro and JR, not in the Freepass)", "¥764"),
        ("Black eggs at Owakudani (4)", "¥500"),
        ("Lunch + snack", "¥2,500 to ¥3,500"),
        ("Hakone Shrine treasure hall (optional)", "¥500"),
    ],
    replace={
        "07:00": ("06:51", "Odakyu express from Shinjuku to Odawara", "小田急線 急行 新宿→小田原",
                  "The ordinary express (急行) with no seat fee: Shinjuku 6:51, Odawara 8:34. The 7:00 that leaves nearby is a Romancecar with a seat fee, so skip it. If you miss the 6:51, the 7:11 express gets you to Gora at 10:01.",
                  "小田急 新宿駅", G),
        "08:35": ("08:42", "Hakone Tozan line up to Gora", "箱根登山電車 小田原→箱根湯本→強羅",
                  "Odawara 8:42, Hakone-Yumoto 8:57. Change to the mountain train at 9:01, which zig-zags up switchbacks to Gora at 9:46.",
                  "強羅駅", G),
        "09:40": ("09:50", "Cable car Gora to Sounzan", "箱根登山ケーブルカー", "About 10 min. Runs every 15 to 20 min.", "", G),
        "11:40": ("11:40", "Sightseeing cruise to Hakone-machi", "箱根海賊船 桃源台→箱根町",
                  "Boats listed from Togendai around 12:00 and 12:45 in mid-December (Navitime). The winter timetable has fewer boats, so check the next one as soon as you arrive. About 25 to 40 min.",
                  "桃源台港", G),
        "15:15": ("15:30", "Tozan bus to Hakone-Yumoto", "箱根登山バス 元箱根→箱根湯本",
                  "About 35 to 40 min. Covered by the Freepass. Sunset is about 16:40, so this keeps you on the road in daylight.",
                  "元箱根 バス停", G),
        "17:30": ("17:17", "Tozan line down to Odawara", "箱根登山線 湯本→小田原",
                  "Hakone-Yumoto 17:17, Odawara 17:31.", "箱根湯本駅", G),
    },
    add=[
        ("06:18", "Marunouchi line and JR to Shinjuku", "茗荷谷→池袋→新宿",
         "Marunouchi line from platform 2 (Ikebukuro-bound) at 6:18, Ikebukuro 6:23. JR Yamanote line at 6:30, Shinjuku 6:39. Then walk to the Odakyu gates, about 5 to 8 min. Tap in with Suica or PASMO, since this part isn't in the Freepass.",
         "新宿駅 小田急線", G),
        ("17:49", "Odakyu rapid express to Shinjuku", "小田急線 快速急行 小田原→新宿",
         "Odawara 17:49, Shinjuku 19:18. No seat fee. The 2-day Freepass ends when you go out through the Shinjuku gates.",
         "小田原駅 小田急線", G),
        ("19:22", "JR and Marunouchi line home", "新宿→御茶ノ水→茗荷谷",
         "JR Chuo rapid line 19:22 to Ochanomizu (19:31), then the Marunouchi line at 19:37 (Ikebukuro-bound), Myogadani 19:44.",
         "茗荷谷駅", G),
    ],
    retime={"10:00": "10:05", "12:20": "12:40", "13:15": "13:35", "13:45": "14:00", "16:00": "16:10"},
    watch_replace={
        "The Freepass covers one Odakyu round trip from Shinjuku. Romancecar seats cost extra.":
        "Take the 6:51 express, not the 7:00 Romancecar. The Freepass covers Odakyu from Shinjuku and back, not the Metro and JR legs to Myogadani.",
    },
    watch_add=["The 2-day Freepass ends when you exit at Shinjuku tonight, so it won't cover Sat Dec 26."],
),

"manazuru": dict(
    leave="9:45 from Myogadani", home="22:30 at Myogadani", budget="about ¥10,500",
    budget_lines=[
        ("Myogadani to Manazuru, Metro + JR", "¥1,960"),
        ("Manazuru to Hakone-Yumoto, JR + Tozan line", "¥613"),
        ("Tenzan entry, cash", "¥1,450"),
        ("Seafood lunch at Unisei, cash (estimate)", "about ¥3,500"),
        ("Curry dinner (estimate). Dinner at Tenzan instead: prices not posted", "about ¥1,500"),
        ("Hakone-Yumoto to Myogadani, Tozan + Odakyu + JR + Metro (¥2,320 on the later JR route)", "¥1,638"),
    ],
    replace={
        "10:32": ("09:45", "Marunouchi line to Tokyo", "茗荷谷→東京",
                  "Marunouchi line from platform 1 (Ogikubo-bound) at 9:45, Tokyo 9:57. About 6 min on foot to the JR Tokaido line, platform 10.",
                  "茗荷谷駅", G),
        "12:00": ("11:50", "Walk down to Manazuru port", "真鶴港",
                  "About 33 min on foot (2.5 km), downhill from the station to the harbour. In by about 12:25 for your 12:30 table.",
                  "真鶴港", G),
        "15:58": ("15:58", "Train to Odawara, then up to Hakone-Yumoto", "東海道線 真鶴→小田原・箱根登山線",
                  "Manazuru 15:58, Odawara 16:10. Change to the Hakone Tozan line at 16:21, Hakone-Yumoto 16:35.",
                  "箱根湯本駅", G),
        "18:00": ("18:00", "Tenzan hot spring", "天山湯治郷",
                  "A day-use onsen with outdoor baths by the river. Open until 23:00 (last entry 22:00) on Dec 26, confirmed by phone and on Tenzan's site. ¥1,450, cash only. Tattoos are OK. The men's steam bath is closed for work until Dec 31. Soak until about 19:55, then walk back for the 20:17 train.",
                  "天山湯治郷", "see"),
        "21:14": ("20:17", "Train home to Myogadani", "箱根登山線・小田急線・山手線・丸ノ内線",
                  "Tozan line from Yumoto 20:17, Odawara 20:31. Odakyu rapid express 20:34 (no seat fee), Shinjuku 22:03. JR Yamanote line 22:11 to Ikebukuro (22:20), Marunouchi line 22:26, Myogadani 22:30. A little later and still comfortable: Yumoto 20:36, JR Tokaido line from Odawara 20:57, Myogadani 22:59 (¥2,320).",
                  "箱根湯本駅", G),
    },
    add=[
        ("10:03", "Tokaido line from Tokyo to Manazuru", "東海道線 東京→真鶴",
         "A local train to Atami with no change: Tokyo 10:03, Manazuru 11:46. Saturday timetable on Jorudan, checked Dec 22. It gets you in 15 min earlier than the 10:32 would, which helps with the walk to your 12:30 table.",
         "東京駅", G),
    ],
    watch_replace={
        "Leave Tenzan by about 20:50 to walk back for the 21:14 train.":
        "Leave Tenzan by about 20:00 to walk back for the 20:17 train. The 20:36 is the later choice, home at 22:59.",
        "Lunch at Unisei is booked for 12:30, so leave Manazuru station by about 12:00.":
        "Lunch at Unisei is booked for 12:30. You reach Manazuru at 11:46, which leaves time for the 33 min walk.",
    },
    watch_add=["Forecasts on Dec 21 said snow is possible on low ground around Tokyo on Dec 26. Check the forecast and JR East's train status that morning."],
    plan_b=dict(title="Backup: skip the curry and eat at Tenzan", steps=[
        ("16:35", "Straight to Tenzan", "From Hakone-Yumoto station, walk about 15 min, or take the Tozan bus K line from stop 4 to Okuyumoto Iriguchi (about 10 min). In by about 17:00."),
        ("17:00", "Soak first", "Outdoor baths by the river. ¥1,450, cash only."),
        ("17:30", "Dinner inside Tenzan", "Rakuten (楽天, 2F) dips shabu-shabu in the hot spring water: dinner 17:30 to 22:00, last order 21:00. Yamaboshi (山法師, 1F) serves grated yam and eel dishes: dinner 18:00 to 22:00, last order 21:00. Tenzan's year-end notice (Dec 20) says both are open on Dec 26, can stop taking orders early when busy, and take no reservations. Prices aren't posted on its site."),
        ("18:30", "Soak again", "Back to the baths after dinner. Leave by about 20:00."),
        ("20:17", "Same train home", "Yumoto 20:17, Myogadani 22:30. Or the 20:36, Myogadani 22:59."),
    ]),
),

"nikko": dict(
    leave="5:39 from Myogadani", home="21:04 at Myogadani", budget="about ¥13,000 to ¥15,000",
    budget_add=[("Metro from Myogadani to Asakusa and back", "¥928")],
    add=[
        ("05:39", "Metro to Asakusa", "茗荷谷→本郷三丁目→上野御徒町→浅草",
         "Marunouchi line 5:39 to Hongo-sanchome, Oedo line 5:53 to Ueno-okachimachi, Ginza line 5:58, Asakusa 6:05. Tobu's Asakusa station is next to the Ginza line exits, so you have about 25 min. The 5:52 from Myogadani also works but reaches Asakusa at 6:16 on the Toei line, which is tight for 6:30.",
         "東武浅草駅", G),
        ("20:40", "Metro home", "浅草→上野広小路→本郷三丁目→茗荷谷",
         "Ginza line 20:40 to Ueno-hirokoji, Oedo line 20:51 to Hongo-sanchome, Marunouchi line 21:00, Myogadani 21:04.",
         "茗荷谷駅", G),
    ],
    watch_add=["Leave Myogadani on the 5:39. The 5:52 is the last one that works and leaves only about 14 min at Asakusa."],
),

"ashikaga": dict(
    leave="9:21 from Myogadani", home="21:21 at Myogadani", budget="about ¥8,000",
    budget_replace={
        "Tobu Asakusa to Ashikagashi": ("Myogadani to Ashikagashi, Metro + JR + Tobu", "¥1,515"),
        "JR back via Oyama (estimate)": ("JR back to Myogadani via Oyama", "¥2,268"),
    },
    replace={
        "10:00": ("09:21", "Trains to Ashikagashi", "茗荷谷→池袋→赤羽→久喜→館林→足利市",
                  "Marunouchi line 9:21 to Ikebukuro, JR Saikyo line 9:30 to Akabane, JR Utsunomiya line 9:46 to Kuki, Tobu 10:38 to Tatebayashi, then on to Ashikagashi at 11:26. No seat fees. Faster: the Tobu Ryomo limited express from Kita-Senju at 9:53 reaches Ashikagashi at 11:00 for ¥1,250 more.",
                  "足利市駅", G),
        "11:50": ("11:30", "Walk across the Watarase river", "渡良瀬橋", "10 min from Tobu Ashikagashi into the old town.", "渡良瀬橋", G),
        "18:45": ("18:47", "JR home via Oyama", "両毛線→小山→宇都宮線→東京→茗荷谷",
                  "Ryomo line from Ashikaga Flower Park 18:47 to Oyama (19:23). Utsunomiya line 19:34, change at Oku to the 20:48 for Tokyo (21:00), then the Marunouchi line at 21:09, Myogadani 21:21.",
                  "あしかがフラワーパーク駅", G),
    },
    text_replace={"On the Dec 26 backup you can go in.": "On the Sun Dec 27 backup you can go in."},
    watch_replace={
        "Ashikaga Gakko is closed Dec 29 to 31, and two good restaurants close on Tuesdays. The Sat Dec 26 backup gets both.":
        "Ashikaga Gakko is closed Dec 29 to 31, and two good restaurants close on Tuesdays. The Sun Dec 27 backup gets both.",
        "The return fare and time via Oyama are estimates. Check Jorudan or Navitime for the exact connection.":
        "Ryomo line trains run 30 to 60 min apart. If you miss the 18:47, check the next one before you leave the park.",
    },
),

"kamakura-enoshima": dict(
    retime={"09:10": "09:20", "09:45": "10:00", "10:30": "10:40"},
    leave="7:35 from Myogadani", home="21:20 at Myogadani", budget="about ¥7,300",
    budget_add=[("Myogadani to Shinjuku and back (Metro and JR, not in the Freepass)", "¥754")],
    replace={
        "08:00": ("07:35", "To Shinjuku, then Odakyu to Fujisawa", "茗荷谷→池袋→新宿→藤沢",
                  "Marunouchi line 7:35 to Ikebukuro, JR Saikyo line 7:45, Shinjuku 7:51. Odakyu rapid express 8:10, no change, Fujisawa 9:06. Buy the Enoshima-Kamakura Freepass (¥1,640) in EMot or at Shinjuku before the 8:10.",
                  "新宿駅 小田急線", G),
        "18:30": ("18:30", "Dinner by the bridge", "片瀬江ノ島",
                  "Back at Tobiccho or on the bridge street. Or stay for midnight hatsumode at Hachimangu if you're ready for big crowds and a late night.",
                  "片瀬江ノ島駅", "eat"),
    },
    add=[
        ("19:36", "Odakyu home", "片瀬江ノ島→藤沢→新宿→池袋→茗荷谷",
         "Katase-Enoshima 19:36, change at Fujisawa to the 19:56 rapid express straight to Shinjuku (20:54). JR Yamanote line 20:59 to Ikebukuro, Marunouchi line 21:15, Myogadani 21:20.",
         "茗荷谷駅", G),
    ],
),

"nokogiri": dict(
    leave="6:34 from Myogadani", home="17:28 at Myogadani", budget="about ¥8,500",
    budget_replace={"JR Tokyo to Hamakanaya and back (about ¥2,090 each way)": ("Myogadani to Hamakanaya and back (¥2,268 each way)", "¥4,536")},
    replace={
        "07:00": ("06:34", "Marunouchi line to Tokyo", "茗荷谷→東京",
                  "Marunouchi line 6:34, Tokyo 6:45. About 5 min on foot to the Sobu rapid platforms underground.",
                  "東京駅 総武快速線", G),
        "07:50": ("06:51", "Sobu rapid and Uchibo line to Hamakanaya", "総武快速線・内房線 東京→本千葉→上総湊→浜金谷",
                  "Jan 1 timetable on Jorudan, checked Dec 22. Tokyo 6:51 (Kimitsu-bound), stay on past Chiba to Hon-Chiba (7:40). Change to the 7:53 local for Kazusa-Minato (8:58), then the 9:00 to Hamakanaya, in at 9:10.",
                  "浜金谷駅", G),
        "15:08": ("15:08", "Local train back to Myogadani", "内房線 浜金谷→君津→東京→茗荷谷",
                  "Hamakanaya 15:08, change at Kimitsu to the 15:39 rapid through to Tokyo (17:12). Marunouchi line 17:17, Myogadani 17:28. The 16:01 from Hamakanaya is the later option (not checked).",
                  "浜金谷駅", G),
    },
    watch_replace={
        "Check the 7:00 Tokyo departure on the day. The Uchibo line times from Chiba are from the holiday timetable.":
        "Times are from the Jan 1 timetable on Jorudan, checked Dec 22. New Year trains can change, so check again on the day.",
    },
),

"kawagoe": dict(
    leave="7:48 from Myogadani", home="16:58 at Myogadani", budget="about ¥4,500",
    budget_replace={"Tobu Tojo Ikebukuro to Kawagoe, each way (estimate)": ("Myogadani to Kawagoe and back, Metro + Tobu", "¥1,318")},
    replace={
        "08:00": ("07:48", "Marunouchi line and Tobu Tojo line to Kawagoe", "茗荷谷→池袋→川越",
                  "Marunouchi line 7:48, Ikebukuro 7:53. Tobu Tojo rapid express 8:00, Kawagoe 8:27. Jan 3 timetable on Jorudan, checked Dec 22.",
                  "川越駅", G),
        "16:00": ("16:08", "Walk to Kawagoe-shi, then home", "川越市→池袋→茗荷谷",
                  "About 10 min on foot from Hon-Kawagoe to Kawagoe-shi station. Tobu Kawagoe Tokkyu 16:18 (no seat fee), Ikebukuro 16:49, Marunouchi line 16:53, Myogadani 16:58.",
                  "川越市駅", G),
    },
    watch_replace={"The train fare is an estimate.": "Train times are from the Jan 3 timetable on Jorudan, checked Dec 22."},
),
}

# Transport leg meta (mode, duration, fare) keyed by (slug, new time)
LEGS_HOME = {
    ("hakone", "06:18"): ("train", "21 min, 1 change", "¥377"),
    ("hakone", "06:51"): ("train", "1h43", "In Freepass"),
    ("hakone", "08:42"): ("train", "1h04 with a change", "In Freepass"),
    ("hakone", "09:50"): ("cable", "10 min", "In Freepass"),
    ("hakone", "10:05"): ("cable", "10 min", "In Freepass"),
    ("hakone", "15:30"): ("bus", "35–40 min", "In Freepass"),
    ("hakone", "17:17"): ("train", "14 min", "In Freepass"),
    ("hakone", "17:49"): ("train", "1h29", "In Freepass"),
    ("hakone", "19:22"): ("train", "22 min, 1 change", "¥387"),
    ("manazuru", "09:45"): ("train", "12 min", "¥178"),
    ("manazuru", "10:03"): ("train", "1h43", "¥1,782"),
    ("manazuru", "11:50"): ("walk", "about 33 min, 2.5 km", "Free"),
    ("manazuru", "15:58"): ("train", "37 min with a change", "¥613"),
    ("manazuru", "20:17"): ("train", "2h13, 3 changes", "¥1,638"),
    ("nikko", "05:39"): ("train", "26 min, 2 changes", "¥464"),
    ("nikko", "20:40"): ("train", "24 min, 2 changes", "¥464"),
    ("ashikaga", "09:21"): ("train", "2h05, 4 changes", "¥1,515"),
    ("ashikaga", "11:30"): ("walk", "10 min", "Free"),
    ("ashikaga", "18:47"): ("train", "2h34, 3 changes", "¥2,268"),
    ("kamakura-enoshima", "07:35"): ("train", "1h31, 2 changes", "¥377 + Freepass ¥1,640"),
    ("kamakura-enoshima", "09:20"): ("train", "about 33 min", "In Freepass"),
    ("kamakura-enoshima", "19:36"): ("train", "1h44, 3 changes", "In Freepass + ¥377"),
    ("nokogiri", "06:34"): ("train", "11 min", "¥178"),
    ("nokogiri", "06:51"): ("train", "2h19, 2 changes", "¥2,090"),
    ("nokogiri", "15:08"): ("train", "2h20, 2 changes", "¥2,268"),
    ("kawagoe", "07:48"): ("train", "39 min, 1 change", "¥659"),
    ("kawagoe", "16:08"): ("train", "50 min incl. 10 min walk", "¥659"),
}


def apply(trips, stop_map, legs):
    for t in trips:
        ed = EDITS.get(t["slug"])
        if not ed:
            continue
        for k in ("leave", "home", "budget", "budget_lines", "plan_b"):
            if k in ed:
                t[k] = ed[k]
        if "budget_replace" in ed:
            t["budget_lines"] = [ed["budget_replace"].get(a, (a, b)) for a, b in t["budget_lines"]]
        t["budget_lines"] = list(t["budget_lines"]) + ed.get("budget_add", [])
        rep, rt, tx = ed.get("replace", {}), ed.get("retime", {}), ed.get("text_replace", {})
        tl = []
        for s in t["timeline"]:
            if s[0] in rep:
                if rep[s[0]] is not None:
                    tl.append(rep[s[0]])
                continue
            s = list(s)
            if s[0] in rt:
                s[0] = rt[s[0]]
            for a, b in tx.items():
                s[3] = s[3].replace(a, b)
            tl.append(tuple(s))
        tl += ed.get("add", [])
        tl.sort(key=lambda s: s[0])
        t["timeline"] = tl
        # move stop photos keyed by old times
        sm = stop_map.get(t["slug"], {})
        for old, new in rt.items():
            if old in sm:
                sm[new] = sm.pop(old)
        wr = ed.get("watch_replace", {})
        t["watch"] = [wr.get(w, w) for w in t["watch"]] + ed.get("watch_add", [])
        t["checked"] = CHECKED_HOME
    legs.update(LEGS_HOME)


# ---- Dec 26 round 12: e-bikes, horses (not confirmed), boat, one soak, dinner at Tenzan ----
G2 = "go"
MANAZURU_V2 = dict(
    leave="7:55 from Myogadani", home="22:30 at Myogadani",
    budget="about ¥21,000 with the horses",
    tagline="Horses in the hills, sea urchin by the harbour, a boat out to the Mitsuishi rocks, e-bikes to the cape, then one riverside soak and dinner at Tenzan.",
    why="A full, active day by the sea: a beginner horse ride, lunch at Unisei, a 30-minute boat trip and e-bikes round the peninsula, then a soak and dinner at Tenzan. The horse ride isn't confirmed yet, so the plan without it is just below.",
    timeline=[
        ("07:55", "Marunouchi line to Tokyo", "茗荷谷→東京",
         "Marunouchi line from platform 1 (Ogikubo-bound) at 7:55, Tokyo 8:07. About 6 min on foot to the JR Tokaido line, platform 10.", "茗荷谷駅", G2),
        ("08:15", "Tokaido line from Tokyo to Manazuru", "東海道線 東京→真鶴",
         "A local train to Atami with no change: Tokyo 8:15, Manazuru 9:55. Saturday timetable on Jorudan, checked Dec 22.", "東京駅", G2),
        ("10:00", "Pick up e-bikes at the station", "真鶴駅 観光案内所 レンタサイクル",
         "Electric-assist bikes from Manazuru's tourist office by the station: ¥1,500 for the day, 10:00 to 16:00. Bring photo ID. Book by phone ahead; not booked yet. No rentals in rain. Take the day rate, since the 3-hour rate (¥1,000) can't be extended. Google lists the office as closing at 15:00, so ask what time the bikes must be back.",
         "真鶴町観光案内所", G2),
        ("10:05", "Ride up to HORSE BASE", "真鶴町岩天辺",
         "Up into the hills north-west of the station, about 15 to 20 min by e-bike (estimate). Phone the stable on arrival for directions, as it asks.",
         "HORSE BASE 真鶴", G2),
        ("11:00", "Beginner horse ride (not confirmed)", "HORSE BASE 乗馬体験",
         "A private 45-minute beginner ride, 11:00 to 11:45, check-in 10:45. ¥8,800 each, paid by card online on Jalan, which takes it only as a request the stable has to accept. The stable's Asoview page says all plans pause from Dec 6 to Mar 6, so it may say no. Nothing requested yet. Cancelled in rain or strong wind. Sneakers, no shorts or skirts. No toilet or changing room.",
         "HORSE BASE 真鶴", "see"),
        ("11:50", "Ride down to Unisei", "うに清",
         "Mostly downhill to the port, about 20 min by e-bike (estimate).", "うに清 真鶴", G2),
        ("12:30", "Seafood lunch at Unisei", "うに清",
         "Known for sea urchin, aji tataki and kinme (golden-eye snapper). Open 11:00 to 19:00, closed Thursdays and the 2nd Friday, so Sat Dec 26 is open. Booked for 12:30. Cash only.",
         "うに清 真鶴", "eat"),
        ("13:40", "Ride to the boat pier", "真鶴港 魚座",
         "About 1.2 km along the harbour, 5 min by e-bike. Buy boat tickets by 13:50.", "真鶴半島遊覧船", G2),
        ("14:00", "Sightseeing boat out to the Mitsuishi rocks", "真鶴半島遊覧船",
         "About 30 min out to the Mitsuishi rocks and back, from beside the Uoza building at the port. ¥1,500, cash only. Winter boats leave hourly from 10:00, the last at 15:00, and run Saturday to Monday. They don't sail in strong wind or high waves, or on winter holiday days (no dates given). Phone that morning to check it's sailing.",
         "真鶴半島遊覧船", "see"),
        ("14:35", "Ride up through the Ohayashi forest to the cape", "御林→真鶴岬",
         "About 3 km, mostly uphill under old pines and camphor trees, about 15 min by e-bike (estimate).", "真鶴岬", G2),
        ("14:50", "Cape Manazuru and the Mitsuishi steps", "真鶴岬・三ツ石",
         "Lock the bikes at the cape. Look out over Sagami Bay, then take the stone steps down to the rocky shore facing the rocks you saw from the boat. The rocks can be wet. The cape's shop and cafe is open Saturdays until 16:30.",
         "真鶴岬", "see"),
        ("15:25", "Ride back to the station", "真鶴岬→真鶴駅",
         "About 4 km along the peninsula road, about 20 min by e-bike (estimate). Return the bikes by about 15:50.", "真鶴駅", G2),
        ("15:58", "Train to Odawara, then up to Hakone-Yumoto", "東海道線 真鶴→小田原・箱根登山線",
         "Manazuru 15:58, Odawara 16:10. Change to the Hakone Tozan line at 16:21, Hakone-Yumoto 16:35.", "箱根湯本駅", G2),
        ("16:40", "To Tenzan", "箱根湯本→天山湯治郷",
         "About 15 min on foot, or the Tozan bus K line from stop 4 to Okuyumoto Iriguchi (about 10 min).", "天山湯治郷", G2),
        ("17:00", "Tenzan hot spring, one soak", "天山湯治郷",
         "A day-use onsen with outdoor baths by the river. Open until 23:00 (last entry 22:00) on Dec 26, confirmed by phone and on Tenzan's site. ¥1,450, cash only. Tattoos are OK. The men's steam bath is closed for work until Dec 31. Soak until about 18:30.",
         "天山湯治郷", "see"),
        ("18:30", "Dinner inside Tenzan", "天山 楽天・山法師",
         "Rakuten (楽天, 2F) dips shabu-shabu in the hot spring water: dinner 17:30 to 22:00. Yamaboshi (山法師, 1F) serves grated yam and eel dishes: dinner 18:00 to 22:00. Last orders 21:00 at both, no reservations, and they can stop taking orders early when busy (Tenzan's year-end notice, Dec 20). Prices aren't posted on its site.",
         "天山湯治郷", "eat"),
        ("19:55", "Walk back to Hakone-Yumoto station", "天山湯治郷→箱根湯本駅", "About 15 min on foot.", "箱根湯本駅", G2),
        ("20:17", "Train home to Myogadani", "箱根登山線・小田急線・山手線・丸ノ内線",
         "Tozan line from Yumoto 20:17, Odawara 20:31. Odakyu rapid express 20:34 (no seat fee), Shinjuku 22:03. JR Yamanote line 22:11 to Ikebukuro (22:20), Marunouchi line 22:26, Myogadani 22:30. A little later and still comfortable: Yumoto 20:36, JR Tokaido line from Odawara 20:57, Myogadani 22:59 (¥2,320).",
         "箱根湯本駅", G2),
    ],
    plans=[
        dict(title="Without the horses: leave at 9:45", steps=[
            ("09:45", "Marunouchi line to Tokyo", "Tokyo 9:57, then the 10:03 Tokaido line, Manazuru 11:46."),
            ("11:50", "E-bikes, then down to the port", "Pick up bikes at the station (day rate ¥1,500) and ride down to Unisei, about 10 min."),
            ("12:30", "Lunch at Unisei", "Then the same afternoon as above: the 14:00 boat, the cape by bike, the 15:58 train, Tenzan and home at 22:30."),
        ]),
        dict(title="Curry instead of dinner at Tenzan", steps=[
            ("16:50", "Line up at Hakone Curry Kokoro", "About 5 min on foot from Yumoto station. Dinner opens at 17:00 and it's busy on Saturdays."),
            ("17:50", "Walk to Tenzan", "About 15 min on foot."),
            ("18:00", "Tenzan, one soak", "Soak until about 19:55, then walk back for the same 20:17 train, Myogadani 22:30."),
        ]),
        dict(title="If it rains, snows or the sea is rough", steps=[
            ("", "Rough sea only", "The boat stops but the bikes still run. Skip the boat and spend longer at the cape, or visit the Nakagawa Kazumasa art museum in the forest (9:30 to 16:30, last entry 16:00, ¥600; its year-end closing days weren't checked)."),
            ("09:45", "Rain or snow: leave later", "No bikes or horse ride in rain. Take the 9:45 from Myogadani and the 10:03 from Tokyo, Manazuru 11:46."),
            ("11:50", "Walk down to Unisei", "About 33 min on foot, downhill."),
            ("12:30", "Lunch at Unisei", ""),
            ("13:30", "Nakagawa Kazumasa art museum", "Indoors, in the forest on the road to the cape, about 20 min uphill on foot from the port (estimate). Paintings and calligraphy by Nakagawa Kazumasa. ¥600."),
            ("14:40", "Cape if it clears, or back to the station", "The walk back to the station is about 50 min. A bus runs from the cape to the station, but its times weren't checked. Then the 15:58 train and the same evening."),
        ]),
    ],
    sights_add=[
        ("HORSE BASE beginner ride (not confirmed)", "11:00, 13:00 or 15:00 on Jalan, as a request only", "¥8,800 each"),
        ("Manazuru sightseeing boat", "Hourly from 10:00, last 15:00 in winter, Sat to Mon", "¥1,500, cash only"),
        ("E-bikes at the station tourist office", "10:00 to 16:00 (Google lists the office closing 15:00)", "¥1,500 a day"),
        ("Nakagawa Kazumasa art museum (bad weather)", "9:30 to 16:30, last entry 16:00", "¥600"),
    ],
    budget_lines=[
        ("Myogadani to Manazuru, Metro + JR", "¥1,960"),
        ("E-bike, day rate", "¥1,500"),
        ("Horse ride, not confirmed", "¥8,800"),
        ("Seafood lunch at Unisei, cash (estimate)", "about ¥3,500"),
        ("Sightseeing boat, cash", "¥1,500"),
        ("Manazuru to Hakone-Yumoto, JR + Tozan line", "¥613"),
        ("Tenzan entry, cash", "¥1,450"),
        ("Dinner at Tenzan (prices not posted) or curry (about ¥1,500)", "not included"),
        ("Hakone-Yumoto to Myogadani (¥2,320 on the later JR route)", "¥1,638"),
    ],
    watch=[
        "Unisei, the boat and Tenzan are cash only.",
        "The horse ride isn't confirmed. Jalan takes it only as a request, and the stable's Asoview page says it's closed Dec 6 to Mar 6.",
        "Rain cancels the bikes and the horse ride, and wind or high waves cancel the boat. The bad-weather version is under the plan.",
        "Ride times on the peninsula are estimates. Leave the cape by about 15:25 to return the bikes and catch the 15:58.",
        "Leave Tenzan by about 19:55 to walk back for the 20:17. The 20:36 is the later choice, home at 22:59.",
        "Forecasts on Dec 21 said snow is possible on low ground around Tokyo on Dec 26. Check the forecast and JR East's train status that morning.",
    ],
    stops={"12:30": "manazuru_port", "14:00": "mitsuishi", "14:35": "ohayashi", "14:50": "cape_manazuru", "17:00": "rotenburo"},
    legs={
        ("manazuru", "07:55"): ("train", "12 min", "¥178"),
        ("manazuru", "08:15"): ("train", "1h40", "¥1,782"),
        ("manazuru", "10:00"): ("bike", "", "¥1,500 a day"),
        ("manazuru", "10:05"): ("bike", "about 15–20 min", "In bike rental"),
        ("manazuru", "11:50"): ("bike", "about 20 min", "In bike rental"),
        ("manazuru", "13:40"): ("bike", "5 min, 1.2 km", "In bike rental"),
        ("manazuru", "14:35"): ("bike", "about 15 min, 3 km", "In bike rental"),
        ("manazuru", "15:25"): ("bike", "about 20 min, 4 km", "In bike rental"),
        ("manazuru", "15:58"): ("train", "37 min with a change", "¥613"),
        ("manazuru", "16:40"): ("walk", "about 15 min", "Free (bus fare if you ride)"),
        ("manazuru", "19:55"): ("walk", "about 15 min", "Free"),
        ("manazuru", "20:17"): ("train", "2h13, 3 changes", "¥1,638"),
    },
)


def apply_v2(trips, stop_map, legs):
    m = MANAZURU_V2
    for t in trips:
        if t["slug"] != "manazuru":
            continue
        for k in ("leave", "home", "budget", "tagline", "why", "timeline", "plans", "budget_lines", "watch"):
            t[k] = m[k]
        t.pop("plan_b", None)
        t["sights"] = list(t["sights"]) + m["sights_add"]
    stop_map["manazuru"] = dict(m["stops"])
    legs.update(m["legs"])


# ---- Dec 26 round 13: options side by side (nothing decided yet) ----
_T = {s[0]: s for s in MANAZURU_V2["timeline"]}
_EVE = [_T["15:58"], _T["16:40"], _T["17:00"], _T["18:30"], _T["19:55"], _T["20:17"]]
_EVE_LEGS = {k: v for (sl, k), v in ((key, val) for key, val in MANAZURU_V2["legs"].items()) if k in ("15:58", "16:40", "19:55", "20:17")}

def _opt_steps_1():
    return [_T[k] for k in ("07:55", "08:15", "10:00", "10:05", "11:00", "11:50", "12:30", "13:40", "14:00", "14:35", "14:50", "15:25")] + _EVE

_LATE_START = [
    ("09:15", "Marunouchi line to Tokyo", "茗荷谷→東京",
     "Marunouchi line from platform 1 (Ogikubo-bound) at 9:15, Tokyo 9:27. About 6 min on foot to the JR Tokaido line, platform 10.", "茗荷谷駅", "go"),
    ("09:37", "Tokaido line from Tokyo to Manazuru", "東海道線 東京→真鶴",
     "A local train to Atami with no change: Tokyo 9:37, Manazuru 11:17. Saturday timetable on Jorudan, checked Dec 22.", "東京駅", "go"),
    ("11:20", "Pick up e-bikes at the station", "真鶴駅 観光案内所 レンタサイクル",
     "Electric-assist bikes from Manazuru's tourist office by the station: ¥1,500 for the day. Bring photo ID. Book by phone ahead; not booked yet. No rentals in rain. Check by phone whether the bikes are due back at 15:00 or 16:00.", "真鶴町観光案内所", "go"),
    ("11:25", "Ride down to the boat pier", "真鶴港 魚座",
     "About 2.5 km downhill, about 10 min (estimate). Buy boat tickets by 11:50.", "真鶴半島遊覧船", "go"),
    ("12:00", "Sightseeing boat out to the Mitsuishi rocks", "真鶴半島遊覧船",
     "About 30 min out to the Mitsuishi rocks and back, from beside the Uoza building at the port. ¥1,500, cash only. Winter boats leave hourly from 10:00 (last 15:00), Saturday to Monday, and stop in strong wind, high waves or on winter holiday days (no dates given). Phone that morning to check it's sailing.", "真鶴半島遊覧船", "see"),
    ("12:30", "Ride to Unisei for lunch", "うに清",
     "About 1.2 km along the harbour, 5 min by e-bike, so you reach your 12:30 table at about 12:35. Worth telling Unisei you'll be a few minutes late. Sea urchin, aji tataki and kinme. Booked for 12:30. Cash only.", "うに清 真鶴", "eat"),
]

OPTIONS = [
    dict(key="o1", open=True, title="1. Early start with the horse ride",
         leave="7:55", includes="E-bikes, horse ride at 11:00 (not confirmed), Unisei, 14:00 boat, cape, Tenzan",
         cost="about ¥21,000 + dinner", home="22:30",
         status="Fits with room to spare if the bikes are due back at 16:00.",
         if15=("If the bikes are due back at 15:00: after the 14:00 boat, ride straight back to the station (about 12 min uphill), "
               "return the bikes by 15:00 and take the 15:10 train, Hakone-Yumoto 15:55. You'd skip the cape, but you see the Mitsuishi rocks from the boat, and you get more time at Tenzan."),
         steps=_opt_steps_1(), stops={"11:00": None, "12:30": "manazuru_port", "14:00": "mitsuishi", "14:50": "cape_manazuru", "17:00": "rotenburo"}),
    dict(key="o2", open=False, title="2. Later start, no horses",
         leave="9:15", includes="E-bikes, 12:00 boat, Unisei, cape, Tenzan",
         cost="about ¥12,000 + dinner", home="22:30",
         status="Works. You reach Unisei about 5 min after 12:30. Leaving at 9:45 and taking the 14:00 boat after lunch avoids that.",
         if15=("If the bikes are due back at 15:00: leave the cape by about 14:30, return the bikes by 14:50 and take the 15:10 train, Hakone-Yumoto 15:55. "
               "With a 16:00 return you can stay at the cape longer, or add the Nakagawa Kazumasa art museum in the forest (¥600), and take the 15:58."),
         steps=_LATE_START + [
             ("13:30", "Ride up through the Ohayashi forest to the cape", "御林→真鶴岬",
              "About 1.5 km uphill under old pines and camphor trees, about 15 min by e-bike (estimate).", "真鶴岬", "go"),
             ("13:45", "Cape Manazuru and the Mitsuishi steps", "真鶴岬・三ツ石",
              "Lock the bikes at the cape. Look out over Sagami Bay, then take the stone steps down to the rocky shore facing the rocks you saw from the boat. The cape's shop and cafe is open Saturdays until 16:30.", "真鶴岬", "see"),
             ("15:25", "Ride back to the station", "真鶴岬→真鶴駅",
              "About 4 km, about 20 min by e-bike (estimate). Return the bikes by about 15:50, or by 15:00 if that's the rule (see below).", "真鶴駅", "go"),
         ] + _EVE,
         stops={"12:00": "mitsuishi", "12:30": "manazuru_port", "13:45": "cape_manazuru", "17:00": "rotenburo"}),
    dict(key="o3", open=False, title="3. Later start with the horse ride at 15:00 (too tight)",
         leave="9:15", includes="E-bikes, 12:00 boat, Unisei, cape, horse ride at 15:00 (not confirmed), Tenzan",
         cost="about ¥21,000 + dinner", home="22:30",
         status="Too tight. The ride ends at 15:45 and the bikes are due back at 16:00 at the latest, with about 10 min of riding in between and no spare time. If the bikes are due back at 15:00, it doesn't work at all.",
         if15="If the bikes are due back at 15:00, this option doesn't work: the horse ride starts at 15:00 and the stable is about 35 to 40 min on foot from the station.",
         steps=_LATE_START + [
             ("13:30", "Ride up through the Ohayashi forest to the cape", "御林→真鶴岬",
              "About 15 min by e-bike (estimate).", "真鶴岬", "go"),
             ("13:45", "Cape Manazuru, quickly", "真鶴岬",
              "About 25 min at the cape. Leave by 14:10.", "真鶴岬", "see"),
             ("14:10", "Ride to HORSE BASE", "真鶴岬→真鶴町岩天辺",
              "About 6 km, mostly uphill, about 30 min by e-bike (estimate). Check-in is 14:45.", "HORSE BASE 真鶴", "go"),
             ("15:00", "Beginner horse ride (not confirmed)", "HORSE BASE 乗馬体験",
              "45 min, 15:00 to 15:45. ¥8,800 each, a request on Jalan the stable has to accept; its Asoview page says it's closed Dec 6 to Mar 6. Nothing requested yet.", "HORSE BASE 真鶴", "see"),
             ("15:45", "Ride down and return the bikes", "真鶴町岩天辺→真鶴駅",
              "About 10 min downhill (estimate), back just before 16:00. No spare time.", "真鶴駅", "go"),
             ("16:13", "Train to Odawara, then up to Hakone-Yumoto", "東海道線 真鶴→小田原・箱根登山線",
              "Manazuru 16:13, Odawara 16:25. Tozan line 16:41, Hakone-Yumoto 16:56.", "箱根湯本駅", "go"),
             ("17:00", "To Tenzan", "箱根湯本→天山湯治郷", "About 15 min on foot, or the Tozan bus K line from stop 4.", "天山湯治郷", "go"),
             ("17:15", "Tenzan hot spring, one soak", "天山湯治郷",
              "Soak until about 18:40, then dinner inside Tenzan (Rakuten or Yamaboshi, last orders 21:00). Leave by 19:55 for the 20:17.", "天山湯治郷", "see"),
             _T["20:17"],
         ],
         stops={"12:00": "mitsuishi", "12:30": "manazuru_port", "13:45": "cape_manazuru", "17:15": "rotenburo"}),
    dict(key="o4", open=False, title="4. Bad weather: rain, snow or rough sea",
         leave="9:45", includes="Walk, Unisei, Nakagawa Kazumasa art museum, cape if it clears, Tenzan",
         cost="about ¥10,000 + dinner", home="22:30",
         status="Rain cancels the bikes and the horse ride, and wind or high waves cancel the boat. If only the sea is rough, keep the bikes and skip the boat.",
         if15="",
         steps=[
             ("09:45", "Marunouchi line to Tokyo", "茗荷谷→東京", "Marunouchi line at 9:45, Tokyo 9:57.", "茗荷谷駅", "go"),
             ("10:03", "Tokaido line from Tokyo to Manazuru", "東海道線 東京→真鶴", "Tokyo 10:03, Manazuru 11:46, no change.", "東京駅", "go"),
             ("11:50", "Walk down to Unisei", "真鶴港", "About 33 min on foot (2.5 km), downhill.", "うに清 真鶴", "go"),
             ("12:30", "Seafood lunch at Unisei", "うに清", "Booked for 12:30. Cash only.", "うに清 真鶴", "eat"),
             ("13:30", "Nakagawa Kazumasa art museum", "中川一政美術館",
              "Indoors, in the forest on the road to the cape, about 20 min uphill on foot from the port (estimate). Paintings and calligraphy by Nakagawa Kazumasa. 9:30 to 16:30, last entry 16:00, ¥600. Its year-end closing days weren't checked.", "中川一政美術館", "see"),
             ("14:40", "Cape if it clears, or back to the station", "真鶴岬",
              "The walk back to the station is about 50 min. A bus runs from the cape to the station, but its times weren't checked.", "真鶴岬", "go"),
         ] + _EVE,
         stops={"12:30": "manazuru_port", "17:00": "rotenburo"}),
]

_OPT_LEGS = {
    "o1": dict(MANAZURU_V2["legs"]),
    "o2": {"09:15": ("train", "12 min", "¥178"), "09:37": ("train", "1h40", "¥1,782"), "11:20": ("bike", "", "¥1,500 a day"),
           "11:25": ("bike", "about 10 min, 2.5 km", "In bike rental"), "13:30": ("bike", "about 15 min", "In bike rental"),
           "15:25": ("bike", "about 20 min, 4 km", "In bike rental")},
    "o3": {"09:15": ("train", "12 min", "¥178"), "09:37": ("train", "1h40", "¥1,782"), "11:20": ("bike", "", "¥1,500 a day"),
           "11:25": ("bike", "about 10 min, 2.5 km", "In bike rental"), "13:30": ("bike", "about 15 min", "In bike rental"),
           "14:10": ("bike", "about 30 min, 6 km", "In bike rental"), "15:45": ("bike", "about 10 min", "In bike rental"),
           "16:13": ("train", "43 min with a change", "¥613"), "17:00": ("walk", "about 15 min", "Free")},
    "o4": {"09:45": ("train", "12 min", "¥178"), "10:03": ("train", "1h43", "¥1,782"), "11:50": ("walk", "about 33 min, 2.5 km", "Free"),
           "14:40": ("walk", "about 50 min to the station", "Free")},
}
for k in ("o2", "o3", "o4"):
    for tm in ("15:58", "16:40", "19:55", "20:17"):
        _OPT_LEGS[k].setdefault(tm, MANAZURU_V2["legs"][("manazuru", tm)])
_OPT_LEGS["o1"] = {tm: v for (sl, tm), v in _OPT_LEGS["o1"].items()}

CURRY_PLAN = dict(title="Curry instead of dinner at Tenzan (any option)", steps=[
    ("16:50", "Line up at Hakone Curry Kokoro", "About 5 min on foot from Yumoto station. Dinner opens at 17:00 and it's busy on Saturdays."),
    ("17:50", "Walk to Tenzan", "About 15 min on foot."),
    ("18:00", "Tenzan, one soak", "Soak until about 19:55, then walk back for the 20:17 train, Myogadani 22:30."),
])


def apply_v3(trips, stop_map, legs):
    for t in trips:
        if t["slug"] != "manazuru":
            continue
        t["options"] = OPTIONS
        t["plans"] = [CURRY_PLAN]
        t["timeline"] = OPTIONS[0]["steps"]
        t["leave"] = "7:55 to 9:45 from Myogadani (pick an option)"
        t["home"] = "22:30 at Myogadani"
        t["budget"] = "about ¥10,000 to ¥21,000 + dinner"
        t["why"] = ("Nothing is decided yet, so this page shows four ways to do the day. All of them keep your 12:30 Unisei table, "
                    "end with one soak and dinner at Tenzan, and get you back to Myogadani at 22:30.")
        t["tagline"] = "Horses, a boat out to the Mitsuishi rocks, e-bikes and sea urchin by the harbour, then one riverside soak and dinner at Tenzan."
        t["watch"] = [w for w in t["watch"] if not w.startswith("Ride times")] + [
            "Ride times on the peninsula are estimates. Check by phone whether the bikes are due back at 15:00 or 16:00, and that the boat is sailing."]
    for o in OPTIONS:
        sl = "manazuru-" + o["key"]
        stop_map[sl] = {k: v for k, v in o["stops"].items() if v}
        for tm, v in _OPT_LEGS[o["key"]].items():
            legs[(sl, tm)] = v


# ---- Dec 26 round 14 (Dec 24): the picked plan, 3 PM horse ride booked ----
FINAL = [
    _LATE_START[0], _LATE_START[1],
    ("11:20", "Pick up e-bikes at the station", "真鶴駅 観光案内所 レンタサイクル",
     "Electric-assist bikes from Manazuru's tourist office by the station: ¥1,500 for the day. Bring photo ID. No rentals in rain. Not confirmed as reserved yet: the office takes phone bookings, and Friday Dec 25 is the last day to book for Saturday.", "真鶴町観光案内所", "go"),
    _LATE_START[3], _LATE_START[4], _LATE_START[5],
    ("13:30", "Ride up into the Ohayashi forest", "御林",
     "About 1.3 km uphill from the port on the road into the forest, about 8 min by e-bike (estimate).", "真鶴町 御林", "go"),
    ("13:40", "Walk in the Ohayashi forest", "御林 遊歩道",
     "About 20 min on the forest paths under old pines and camphor trees, some over 350 years old. Leave the forest by 14:00.", "真鶴町 御林", "see"),
    ("14:00", "Ride back to the station and return the bikes", "御林→真鶴駅",
     "About 4 km back along the peninsula road, mostly uphill, about 20 min by e-bike (estimate). Bikes back by about 14:25.", "真鶴駅", "go"),
    ("14:30", "The stable's car picks you up at the station", "真鶴駅",
     "HORSE BASE collects you from Manazuru station and brings you back after the ride. The stable told you by phone that pickup and drop-off are at the station only.", "真鶴駅", "go"),
    ("15:00", "Beginner horse ride (booked)", "HORSE BASE 乗馬体験",
     "A 45-minute beginner ride, 15:00 to 15:45, reserved by phone for the two of you. ¥8,800 each. Cancelled in rain or strong wind. Sneakers, no shorts or skirts. No toilet or changing room.", "HORSE BASE 真鶴", "see"),
    ("15:50", "The stable's car back to the station", "真鶴駅", "Dropped at Manazuru station at about 16:00.", "真鶴駅", "go"),
    ("16:00", "Taxi to Cape Manazuru", "真鶴駅→真鶴岬",
     "About 4 km, about 10 min. The last bus from the cape I found leaves at 15:29, so take a taxi both ways. Ask the driver to come back for you at 16:45, as there may be no taxis waiting at the cape.", "真鶴岬", "go"),
    ("16:10", "Sunset at Cape Manazuru and the Mitsuishi rocks", "真鶴岬・三ツ石",
     "Take the stone steps down to the rocky shore facing the Mitsuishi rocks you saw from the boat. Sunset is about 16:35, but the sun may drop behind the Izu hills around 16:15 (an estimate). Start back up the steps by 16:30, as it gets dark fast and the rocks can be wet. The cape's shop and cafe is open Saturdays until 16:30.", "真鶴岬", "see"),
    ("16:45", "Taxi back to the station", "真鶴岬→真鶴駅", "About 10 min.", "真鶴駅", "go"),
    ("17:16", "Train to Odawara, then up to Hakone-Yumoto", "東海道線 真鶴→小田原・箱根登山線",
     "Manazuru 17:16, Odawara 17:28. Hakone Tozan line 17:39, Hakone-Yumoto 17:53. Saturday times on Yahoo Transit, checked Dec 24. Earlier: 16:55 (Yumoto 17:36). Later: 17:40 (Yumoto 18:13).", "箱根湯本駅", "go"),
    ("17:55", "To Tenzan", "箱根湯本→天山湯治郷",
     "About 15 min on foot, or the Tozan bus K line from stop 4 to Okuyumoto Iriguchi (about 10 min).", "天山湯治郷", "go"),
    ("18:10", "Tenzan hot spring, one soak", "天山湯治郷",
     "A day-use onsen with outdoor baths by the river. Open until 23:00 (last entry 22:00) on Dec 26, confirmed by phone and on Tenzan's site. ¥1,450, cash only. Tattoos are OK. The men's steam bath is closed for work until Dec 31. Soak until about 19:00.", "天山湯治郷", "see"),
    ("19:00", "Dinner inside Tenzan", "天山 楽天・山法師",
     "Rakuten (楽天, 2F) dips shabu-shabu in the hot spring water; Yamaboshi (山法師, 1F) serves grated yam and eel dishes. Last orders 21:00 at both, no reservations, and they can stop taking orders early when busy (Tenzan's year-end notice, Dec 20). Prices aren't posted. For the 20:17 train, leave Tenzan by 19:55; for a slower dinner, take the 20:36.", "天山湯治郷", "eat"),
    ("19:55", "Walk back to Hakone-Yumoto station", "天山湯治郷→箱根湯本駅", "About 15 min on foot.", "箱根湯本駅", "go"),
    MANAZURU_V2["timeline"][[s[0] for s in MANAZURU_V2["timeline"]].index("20:17")],
]
FINAL_LEGS = {
    "09:15": ("train", "12 min", "¥178"), "09:37": ("train", "1h40", "¥1,782"), "11:20": ("bike", "", "¥1,500 a day"),
    "11:25": ("bike", "about 10 min, 2.5 km", "In bike rental"), "13:30": ("bike", "about 8 min, 1.3 km", "In bike rental"),
    "14:00": ("bike", "about 20 min, 4 km", "In bike rental"), "14:30": ("car", "", "Included"), "15:50": ("car", "about 10 min", "Included"),
    "16:00": ("taxi", "about 10 min, 4 km", "about ¥2,000 (estimate)"), "16:45": ("taxi", "about 10 min", "about ¥2,000 (estimate)"),
    "17:16": ("train", "37 min with a change", "¥613"), "17:55": ("walk", "about 15 min", "Free (bus fare if you ride)"),
    "19:55": ("walk", "about 15 min", "Free"), "20:17": MANAZURU_V2["legs"][("manazuru", "20:17")],
}
FINAL_STOPS = {"12:00": "mitsuishi", "12:30": "manazuru_port", "13:40": "ohayashi", "16:10": "cape_manazuru", "18:10": "rotenburo"}

BAD_WEATHER = dict(title="If it rains, or the sea is rough", steps=[
    ("", "Rain", "The stable cancels in rain or strong wind, and the bike office doesn't rent in rain. Take the same 9:15 start, walk down to Unisei (about 33 min), then the Nakagawa Kazumasa art museum in the forest (indoors, 9:30 to 16:30, last entry 16:00, ¥600; year-end closing days not checked), the forest walk if it eases, and a taxi back to the station. Then Tenzan and the same trains home."),
    ("", "Rough sea only", "The boat stops but the bikes and the horse ride can still run. Skip the 12:00 boat and spend longer in the forest after lunch."),
])
CURRY_V4 = dict(title="Curry instead of dinner at Tenzan", steps=[
    ("17:55", "Hakone Curry Kokoro", "About 5 min on foot from Yumoto station. Dinner is 17:00 to 20:15 and it's busy on Saturdays."),
    ("18:50", "Walk to Tenzan", "About 15 min on foot."),
    ("19:05", "Tenzan, one soak", "Soak until about 20:10, then walk back for the 20:36 train, Myogadani 22:59."),
])

def apply_v4(trips, stop_map, legs):
    for t in trips:
        if t["slug"] != "manazuru":
            continue
        t.pop("options", None)
        t["timeline"] = FINAL
        t["plans"] = [BAD_WEATHER, CURRY_V4]
        t["leave"] = "9:15 from Myogadani"
        t["home"] = "22:30 at Myogadani (or 22:59)"
        t["budget"] = "about ¥23,000 + dinner"
        t["booked_on"] = "Dec 16 and 24"
        t["checked"] = "Dec 24, 2026"
        t["tagline"] = "A boat out to the Mitsuishi rocks, sea urchin by the harbour, a forest walk, a horse ride and sunset at the cape, then one riverside soak and dinner at Tenzan."
        t["why"] = ("Your plan for the day: e-bikes, the 12:00 boat and lunch at Unisei, a walk in the Ohayashi forest, the 3 PM horse ride, "
                    "and sunset at the cape before one soak and dinner at Tenzan. Home at 22:30.")
        t["budget_lines"] = [
            ("Myogadani to Manazuru, Metro + JR", "¥1,960"), ("E-bike, day rate", "¥1,500"),
            ("Seafood lunch at Unisei, cash (estimate)", "about ¥3,500"), ("Sightseeing boat, cash", "¥1,500"),
            ("Horse ride, booked", "¥8,800"),
            ("Two taxi rides to and from the cape, your half (fare not found, estimate)", "about ¥2,000"),
            ("Manazuru to Hakone-Yumoto, JR + Tozan line", "¥613"), ("Tenzan entry, cash", "¥1,450"),
            ("Dinner at Tenzan (prices not posted) or curry (about ¥1,500)", "not included"),
            ("Hakone-Yumoto to Myogadani (¥2,320 on the later JR route)", "¥1,638"),
        ]
        t["watch"] = [
            "Unisei, the boat and Tenzan are cash only. Taxis usually take cards, but bring cash in case.",
            "You reach Unisei at about 12:35. It's worth telling them you'll be a few minutes late.",
            "The e-bikes aren't confirmed as reserved. Friday Dec 25 is the last day to book them for Saturday.",
            "Rain cancels the bikes and the horse ride, and wind or high waves cancel the boat. The backup is under the plan.",
            "No bus runs from the cape after 15:29, so the taxi back at 16:45 matters. Book the return pickup when you're dropped off.",
            "Ride times and taxi fares are estimates.",
            "Leave Tenzan by about 19:55 for the 20:17. The 20:36 is the later choice, home at 22:59.",
            "Check the forecast and JR East's train status that morning.",
        ]
        t["sights"] = [(a, b, c) if not a.startswith("HORSE BASE") else ("HORSE BASE beginner ride (booked)", "15:00 on Sat Dec 26, reserved by phone", "¥8,800 each") for a, b, c in t["sights"]]
    stop_map["manazuru"] = dict(FINAL_STOPS)
    for k in [k for k in legs if k[0] == "manazuru"]:
        del legs[k]
    for tm, v in FINAL_LEGS.items():
        legs[("manazuru", tm)] = v


# ---- Dec 26 round 15 (Dec 25): no e-bikes, no boat ----
_F = {s[0]: s for s in FINAL}
FINAL2 = [
    _F["09:15"], _F["09:37"],
    ("11:30", "Bus from the station into the forest", "伊豆箱根バス 真13 ケープ真鶴行",
     "Izuhakone bus route 真13 towards ケープ真鶴, from stop 3 outside the station at 11:30 (Saturday times on Yahoo Transit, checked Dec 25; buses can run a year-end timetable, so check the board). Get off at 中川一政美術館 (Nakagawa Kazumasa art museum) at 11:39, in the Ohayashi forest. ¥350, IC card OK. The next bus is not until about 13:10.", "真鶴駅", "go"),
    ("11:40", "Walk in the Ohayashi forest", "御林 遊歩道",
     "About 25 min on the forest paths under old pines and camphor trees, some over 350 years old. Start down to the port by about 12:05.", "真鶴町 御林", "see"),
    ("12:05", "Walk down to Unisei", "御林→うに清",
     "About 1.3 km downhill to the port, about 20 min on foot (estimate).", "うに清 真鶴", "go"),
    ("12:30", "Seafood lunch at Unisei", "うに清",
     "Known for sea urchin, aji tataki and kinme (golden-eye snapper). Booked for 12:30. Cash only.", "うに清 真鶴", "eat"),
    ("13:45", "Walk back up to the station", "うに清→真鶴駅",
     "About 2.5 km, uphill through town, about 40 min on foot (estimate). A taxi takes about 5 min if you'd rather save your legs.", "真鶴駅", "go"),
    _F["14:30"], _F["15:00"], _F["15:50"],
    ("16:00", "Taxi to Cape Manazuru", "真鶴駅→真鶴岬",
     "About 4 km, about 10 min. Ask the driver to come back for you at 16:45, as there may be no taxis waiting at the cape. "
     "Cheaper but later: the last bus of the day leaves stop 3 at 16:05 and reaches the cape at 16:25 (¥350), which leaves only about 10 min before sunset. No bus comes back from the cape after that.", "真鶴岬", "go"),
] + [(s[0], s[1], s[2], s[3].replace(" you saw from the boat", ""), s[4], s[5]) for s in FINAL if s[0] >= "16:10"]
FINAL2_LEGS = {k: v for k, v in FINAL_LEGS.items() if k in ("09:15", "09:37", "14:30", "15:50", "16:00", "16:45", "17:16", "17:55", "19:55", "20:17")}
FINAL2_LEGS.update({
    "11:30": ("bus", "9 min", "¥350"), "12:05": ("walk", "about 20 min, 1.3 km", "Free"),
    "13:45": ("walk", "about 40 min, 2.5 km", "Free (taxi about ¥1,000)"),
})
FINAL2_STOPS = {"11:40": "ohayashi", "12:30": "manazuru_port", "16:10": "cape_manazuru", "18:10": "rotenburo"}

BAD_WEATHER2 = dict(title="If it rains", steps=[
    ("", "Rain", "The stable cancels in rain or strong wind. Take the same 11:30 bus but get off at the art museum for the Nakagawa Kazumasa art museum (indoors, 9:30 to 16:30, last entry 16:00, ¥600; year-end closing days not checked), then walk down to Unisei for 12:30. After lunch, take a taxi back to the station and go straight to Tenzan for a longer soak. Same trains home."),
])

def apply_v5(trips, stop_map, legs):
    for t in trips:
        if t["slug"] != "manazuru":
            continue
        t["timeline"] = FINAL2
        t["plans"] = [BAD_WEATHER2, CURRY_V4]
        t["budget"] = "about ¥20,000 + dinner"
        t["checked"] = "Dec 25, 2026"
        t["tagline"] = "A forest walk, sea urchin by the harbour, a horse ride and sunset at the cape, then one riverside soak and dinner at Tenzan."
        t["why"] = ("Your plan for the day: a bus into the Ohayashi forest and a walk down to lunch at Unisei, the 3 PM horse ride, "
                    "and sunset at the cape before one soak and dinner at Tenzan. Home at 22:30.")
        t["budget_lines"] = [
            ("Myogadani to Manazuru, Metro + JR", "¥1,960"), ("Bus to the forest", "¥350"),
            ("Seafood lunch at Unisei, cash (estimate)", "about ¥3,500"),
            ("Horse ride, booked", "¥8,800"),
            ("Two taxi rides to and from the cape, your half (fare not found, estimate)", "about ¥2,000"),
            ("Manazuru to Hakone-Yumoto, JR + Tozan line", "¥613"), ("Tenzan entry, cash", "¥1,450"),
            ("Dinner at Tenzan (prices not posted) or curry (about ¥1,500)", "not included"),
            ("Hakone-Yumoto to Myogadani (¥2,320 on the later JR route)", "¥1,638"),
        ]
        t["watch"] = [
            "Unisei and Tenzan are cash only. Taxis usually take cards, but bring cash in case.",
            "The 11:30 bus is the only one that fits; the next is about 13:10. If you miss it, a taxi to the forest takes about 10 min.",
            "Rain or strong wind cancels the horse ride. The backup is under the plan.",
            "No bus comes back from the cape after the last one arrives at 16:25, so the taxi back at 16:45 matters. Book the return pickup when you're dropped off.",
            "Walking times and taxi fares are estimates.",
            "Leave Tenzan by about 19:55 for the 20:17. The 20:36 is the later choice, home at 22:59.",
            "Check the forecast and JR East's train status that morning.",
        ]
        t["sights"] = [s for s in t["sights"] if not s[0].startswith(("Manazuru sightseeing boat", "E-bikes"))]
        t["sights"] = [("Nakagawa Kazumasa art museum (rainy-day backup)", b, c) if a.startswith("Nakagawa") else (a, b, c) for a, b, c in t["sights"]]
    stop_map["manazuru"] = dict(FINAL2_STOPS)
    for k in [k for k in legs if k[0] == "manazuru"]:
        del legs[k]
    for tm, v in FINAL2_LEGS.items():
        legs[("manazuru", tm)] = v


# ---- Dec 26 round 16 (Dec 25): real walk to Tenzan (1.9 km uphill), buses ----
_TENZAN_UP = ("17:55", "Up to Tenzan by bus or on foot", "箱根湯本→天山湯治郷",
    "Tenzan is 1.9 km from the station, uphill along the old Tokaido road: about 25 to 30 min on foot (Yahoo Transit says 24 min). "
    "Or the Hakone Tozan bus towards 畑宿 (old road line) from stop 4 at 18:15 to 奥湯本入口 at 18:22, then 3 min on foot, ¥260 (Saturday times on Yahoo Transit, checked Dec 25). "
    "A taxi from the station rank takes about 5 min.", "天山湯治郷", "go")
_TENZAN = ("18:25", "Tenzan hot spring, one soak", "天山湯治郷",
    "A day-use onsen with outdoor baths by the river. Open until 23:00 (last entry 22:00) on Dec 26, confirmed by phone and on Tenzan's site. ¥1,450, cash only. Tattoos are OK. The men's steam bath is closed for work until Dec 31. Soak until about 19:00.", "天山湯治郷", "see")
_DINNER = ("19:00", "Dinner inside Tenzan", "天山 楽天・山法師",
    "Rakuten (楽天, 2F) dips shabu-shabu in the hot spring water; Yamaboshi (山法師, 1F) serves grated yam and eel dishes. Last orders 21:00 at both, no reservations, and they can stop taking orders early when busy (Tenzan's year-end notice, Dec 20). Prices aren't posted. "
    "For the 20:17 train you have about 30 min to eat: leave by 19:30 for the bus. With the 20:36 train you have about 50 min.", "天山湯治郷", "eat")
_DOWN = ("19:30", "Back down to Hakone-Yumoto station", "天山湯治郷→箱根湯本駅",
    "Walk 3 min to 奥湯本入口 for the 19:37 bus, at the station 19:52 (Saturday, Yahoo Transit). The next bus, at 20:37, is too late for either train. "
    "On foot it's about 20 to 25 min downhill: leave by about 19:50 for the 20:17, or by 20:10 for the 20:36.", "箱根湯本駅", "go")

CURRY_V6 = dict(title="Curry instead of dinner at Tenzan", steps=[
    ("17:55", "Hakone Curry Kokoro", "About 5 min on foot from Yumoto station. Dinner is 17:00 to 20:15 and it's busy on Saturdays."),
    ("18:50", "Up to Tenzan", "About 25 to 30 min uphill on foot (1.9 km), or about 5 min by taxi."),
    ("19:20", "Tenzan, one soak", "Soak until about 20:05, then walk down (about 20 to 25 min) for the 20:36 train, Myogadani 22:59. The last bus down, at 20:37, is too late."),
])

def apply_v6(trips, stop_map, legs):
    for t in trips:
        if t["slug"] != "manazuru":
            continue
        tl = [s for s in t["timeline"] if s[0] not in ("17:55", "18:10", "19:00", "19:55")]
        i = [s[0] for s in tl].index("20:17")
        t["timeline"] = tl[:i] + [_TENZAN_UP, _TENZAN, _DINNER, _DOWN] + tl[i:]
        t["plans"] = [p if not p["title"].startswith("Curry") else CURRY_V6 for p in t["plans"]]
        t["watch"] = [w for w in t["watch"] if not w.startswith("Leave Tenzan")] + [
            "Tenzan is 1.9 km uphill from Hakone-Yumoto station, not a short stroll. The 18:15 bus up and the 19:37 bus down fit the 20:17 train; the last bus down, at 20:37, fits neither train.",
            "With the 20:17 train, dinner at Tenzan is about 30 min. The 20:36 (home 22:59) gives you about 50 min."]
        t["budget_lines"] = [(a, b) for a, b in t["budget_lines"]] + [("Tozan bus up and down to Tenzan, if you ride", "¥520")]
        t["budget"] = "about ¥21,000 + dinner"
    for k in [("manazuru", "17:55"), ("manazuru", "19:55")]:
        legs.pop(k, None)
    legs[("manazuru", "17:55")] = ("bus", "7 min + 3 min walk, or 25–30 min on foot", "¥260 by bus")
    legs[("manazuru", "19:30")] = ("bus", "15 min + 3 min walk, or 20–25 min on foot", "¥260 by bus")
    stop_map["manazuru"] = {k: v for k, v in stop_map["manazuru"].items() if k != "18:10"}
    stop_map["manazuru"]["18:25"] = "rotenburo"


# ---- Dec 26 round 17 (Dec 25): leave 8:55, cape first by taxi, no sunset ----
def _step(tl, tm):
    return [s for s in tl if s[0] == tm][0]

CURRY_V7 = dict(title="Curry instead of dinner at Tenzan", steps=[
    ("17:00", "Hakone Curry Kokoro", "About 5 min on foot from Yumoto station, so skip the 17:15 bus. Dinner from 17:00, and it's busy on Saturdays."),
    ("18:15", "Bus up to Tenzan", "From stop 4 to 奥湯本入口 at 18:22, then 3 min on foot, ¥260. Or about 25 to 30 min uphill on foot."),
    ("18:25", "Tenzan, one soak", "Soak until about 19:30, then the 19:37 bus down for the 20:17 train, home 22:30."),
])

BAD_WEATHER3 = dict(title="If it rains", steps=[
    ("", "Rain", "The stable cancels in rain or strong wind, and the steps down to the shore get slippery. Take the 11:00 taxi to the Nakagawa Kazumasa art museum in the forest instead (indoors, 9:30 to 16:30, ¥600; year-end closing days not checked), then walk down to Unisei for 12:30. After lunch, take a taxi back to the station and go straight to Tenzan for a longer soak. Same trains home."),
])

def apply_v7(trips, stop_map, legs):
    for t in trips:
        if t["slug"] != "manazuru":
            continue
        old = t["timeline"]
        t["timeline"] = [
            ("08:55", "Marunouchi line to Tokyo", "茗荷谷→東京",
             "Marunouchi line from platform 1 (Ogikubo-bound) at 8:55, Tokyo 9:07. About 6 min on foot to the JR Tokaido line, platform 10.", "茗荷谷駅", "go"),
            ("09:20", "Tokaido line from Tokyo to Manazuru", "東海道線 東京→真鶴",
             "A local train to Atami with no change: Tokyo 9:20, Manazuru 10:58. Saturday times on Yahoo Transit, checked Dec 25. "
             "If you miss it: leave Myogadani at 9:10 for the 9:37 from Tokyo, in at 11:17.", "東京駅", "go"),
            ("11:00", "Taxi to Cape Manazuru", "真鶴駅→真鶴岬",
             "About 4 km, about 10 min. Phone Manazuru Taxi ahead so a car is waiting when the train gets in, as the rank can be empty. "
             "If no taxi comes: the Izuhakone bus 真13 from stop 3 at 11:30 reaches ケープ真鶴 at 11:50 (Saturday, Yahoo Transit; ¥350, IC card OK). "
             "Then see the view from the top only and skip the steps down.", "真鶴岬", "go"),
            ("11:10", "Cape Manazuru and the Mitsuishi shore", "真鶴岬・三ツ石",
             "Look out from the top by the Cape Manazuru building, then take the stone steps down to the rocky shore facing the Mitsuishi rocks. "
             "Start back up by about 11:55. The steps are steep and the rocks can be wet. The cape's shop and cafe opens at 10:00 on Saturdays.", "真鶴岬", "see"),
            ("12:05", "Walk through the forest to Unisei", "御林→うに清",
             "About 1.5 km, about 25 min on foot (estimate): along the Ohayashi forest paths under old pines and camphor trees, some over 350 years old, then down to the port.", "うに清 真鶴", "go"),
            _step(old, "12:30"), _step(old, "13:45"), _step(old, "14:30"), _step(old, "15:00"), _step(old, "15:50"),
            ("16:13", "Train to Odawara, then up to Hakone-Yumoto", "東海道線 真鶴→小田原・箱根登山線",
             "Manazuru 16:13, Odawara 16:25. Hakone Tozan line 16:41, Hakone-Yumoto 16:56. Saturday times on Yahoo Transit, checked Dec 25. "
             "The next train, 16:31, reaches Yumoto at 17:16, just after the bus up to Tenzan leaves.", "箱根湯本駅", "go"),
            ("17:15", "Bus up to Tenzan", "箱根湯本→天山湯治郷",
             "Hakone Tozan bus towards 畑宿 (old road line) from stop 4 at 17:15, at 奥湯本入口 at 17:22, then 3 min on foot. ¥260 (Saturday, Yahoo Transit, checked Dec 25; buses can run a year-end timetable). "
             "Tenzan is 1.9 km uphill from the station: about 25 to 30 min on foot, or about 5 min by taxi.", "天山湯治郷", "go"),
            ("17:30", "Tenzan hot spring, one soak", "天山湯治郷",
             "A day-use onsen with outdoor baths by the river. Open until 23:00 (last entry 22:00) on Dec 26, confirmed by phone and on Tenzan's site. ¥1,450, cash only. Tattoos are OK. The men's steam bath is closed for work until Dec 31. Soak until about 18:30.", "天山湯治郷", "see"),
            ("18:30", "Dinner inside Tenzan", "天山 楽天・山法師",
             "Rakuten (楽天, 2F) opens for dinner at 17:30 and dips shabu-shabu in the hot spring water. Yamaboshi (山法師, 1F) opens for dinner at 18:00 and serves grated yam and eel dishes. "
             "Last orders 21:00 at both, no reservations, and they can stop taking orders early when busy (Tenzan's year-end notice, Dec 20). Prices aren't posted. "
             "You have about an hour before the 19:37 bus. With the 20:36 train you have until about 20:05.", "天山湯治郷", "eat"),
            _step(old, "19:30"), _step(old, "20:17"),
        ]
        t["plans"] = [BAD_WEATHER3, CURRY_V7]
        t["leave"] = "8:55 from Myogadani"
        t["budget"] = "about ¥19,000 + dinner"
        t["checked"] = "Dec 25, 2026"
        t["tagline"] = "Cape Manazuru's rocky shore and forest in the morning, sea urchin by the harbour, a horse ride, then one riverside soak and dinner at Tenzan."
        t["why"] = ("Your plan for the day: a taxi to Cape Manazuru and the steps down to the Mitsuishi shore, a walk through the Ohayashi forest to lunch at Unisei, "
                    "the 3 PM horse ride, then one soak and dinner at Tenzan. Home at 22:30. Sunset is on the Dec 31 Enoshima plan instead.")
        t["weather"] = "Mild by the sea in late December (around 10°C by day), but the cape is windy and Hakone gets cold after dark. A warm layer for after the bath helps."
        t["budget_lines"] = [
            ("Myogadani to Manazuru, Metro + JR", "¥1,960"),
            ("Taxi to the cape, your half (fare not found, estimate)", "about ¥500"),
            ("Seafood lunch at Unisei, cash (estimate)", "about ¥3,500"),
            ("Horse ride, booked", "¥8,800"),
            ("Manazuru to Hakone-Yumoto, JR + Tozan line", "¥613"),
            ("Tozan bus up and down to Tenzan", "¥520"),
            ("Tenzan entry, cash", "¥1,450"),
            ("Dinner at Tenzan (prices not posted) or curry (about ¥1,500)", "not included"),
            ("Hakone-Yumoto to Myogadani (¥2,320 on the later JR route)", "¥1,638"),
        ]
        t["watch"] = [
            "Unisei and Tenzan are cash only. Taxis usually take cards, but bring cash in case.",
            "Phone Manazuru Taxi ahead for the 11:00 pickup. If no car comes, the 11:30 bus reaches the cape at 11:50, with time for the view from the top only.",
            "Rain or strong wind cancels the horse ride. The backup is under the plan.",
            "The stable drops you at the station at about 16:00. The 16:13 train is the one that makes the 17:15 bus up to Tenzan.",
            "Tenzan is 1.9 km uphill from Hakone-Yumoto station. The 17:15 bus up and the 19:37 bus down fit the 20:17 train; the last bus down, at 20:37, fits neither train.",
            "With the 20:17 train you have about an hour for dinner. The 20:36 (home 22:59) gives you about 30 min more, walking down.",
            "Sunset at the cape is not in this plan; you'll catch sunset at Enoshima on Dec 31.",
            "Walking times and the taxi fare are estimates.",
            "Check the forecast and JR East's train status that morning.",
        ]
    keep = {k: v for k, v in legs.items() if k[0] == "manazuru" and k[1] in ("12:30", "13:45", "14:30", "15:50", "19:30", "20:17")}
    for k in [k for k in legs if k[0] == "manazuru"]:
        del legs[k]
    legs.update(keep)
    legs.update({
        ("manazuru", "08:55"): ("train", "12 min", "¥178"),
        ("manazuru", "09:20"): ("train", "1h38", "¥1,782"),
        ("manazuru", "11:00"): ("taxi", "about 10 min, 4 km", "about ¥1,000 (estimate)"),
        ("manazuru", "12:05"): ("walk", "about 25 min, 1.5 km", "Free"),
        ("manazuru", "16:13"): ("train", "43 min with a change", "¥613"),
        ("manazuru", "17:15"): ("bus", "7 min + 3 min walk, or 25–30 min on foot", "¥260 by bus"),
    })
    stop_map["manazuru"] = {"11:10": "cape_manazuru", "12:05": "ohayashi", "12:30": "manazuru_port", "17:30": "rotenburo"}
