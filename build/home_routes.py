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
    retime={"09:10": "09:15"},
    leave="7:35 from Myogadani", home="21:20 at Myogadani", budget="about ¥7,300",
    budget_add=[("Myogadani to Shinjuku and back (Metro and JR, not in the Freepass)", "¥754")],
    replace={
        "08:00": ("07:35", "To Shinjuku, then Odakyu to Fujisawa", "茗荷谷→池袋→新宿→相模大野→藤沢",
                  "Marunouchi line 7:35 to Ikebukuro, JR Saikyo line 7:45, Shinjuku 7:51. Odakyu rapid express 8:01, change at Sagami-Ono to the 8:44 for Fujisawa, in at 9:06. Buy the Enoshima-Kamakura Freepass (¥1,640) in EMot or at Shinjuku before the 8:01.",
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
    ("kamakura-enoshima", "07:35"): ("train", "1h31, 3 changes", "¥377 + Freepass ¥1,640"),
    ("kamakura-enoshima", "09:15"): ("train", "30 min", "In Freepass"),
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
