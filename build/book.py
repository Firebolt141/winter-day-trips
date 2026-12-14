# -*- coding: utf-8 -*-
# What to book before each trip. Checked Dec 13 2026. Booked items marked "booked" (Dec 14).
# level: "booked", "advisable", "optional" or "none"
BOOK = {
    "hakone": [
        ("Romancecar seat (optional)", "optional",
         "On sale one month ahead at 10:00, so Dec 25 seats are on sale now on Odakyu's site. Only needed if you want the faster direct train. The plan works on the rapid express with the Freepass."),
        ("Hakone Freepass", "none", "Buy it on the day at Odakyu Shinjuku. No booking."),
        ("Tamura Ginkatsu-tei table (optional)", "optional",
         "Online booking costs ¥500 a person, non-refundable, and you may still wait. Only matters if you do the loop in reverse."),
    ],
    "nikko": [
        ("Tobu limited express, both ways", "booked",
         "Booked. Out: Revaty Kegon 1, 6:30 from Asakusa, ¥1,850. Back: Kegon 52, 18:41 from Tobu-Nikko, arriving Asakusa 20:35, ¥1,850. Board by showing Tobu's confirmation mail or purchase history. You also need a regular fare ticket for the base fare."),
        ("Chuzenji bus pass", "none", "Buy it on the day at the Tobu-Nikko station desk."),
    ],
    "ashikaga": [
        ("Flower Park illumination ticket (optional)", "optional",
         "Advance tickets are sold online through Lawson Ticket, first come first served. You can also pay at the gate. I couldn't confirm the gate price."),
        ("Trains", "none", "Tobu and JR need no booking. Tap in with Suica or PASMO."),
    ],
    "kamakura-enoshima": [
        ("Nothing to book", "none",
         "The Enoshima-Kamakura Freepass is bought on the day. Tobiccho and the street food are walk-in, so expect queues."),
    ],
    "takao": [
        ("Keio Liner 迎春号 seat", "advisable",
         "Seats for the 1:00, 2:00 and 2:50 trains go on sale Thu Dec 24 at 7:00, and the 4:05 train on Fri Dec 25 at 7:00. ¥400 online through Keio's ticketless service, or ¥500 at the station machine if any are left."),
        ("No-booking fallback", "none",
         "Keio runs all-night local trains to Takaosanguchi on New Year's Eve. The cable car runs through the night from 21:00 on Dec 31 with no booking, only queues."),
    ],
    "kawagoe": [
        ("Nothing to book", "none",
         "Trains and the Kitain market need no booking. Restaurants are walk-in, so expect queues on Jan 3."),
    ],
}
