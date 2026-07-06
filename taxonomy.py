"""
=========================================================
VOSINT-Explorer - taxonomy.py
=========================================================

This file is the "knowledge book" for the application.

Think of it like a notebook that tells the program:

• What topics are important?
• What words belong to each topic?
• Which YouTube news channels are trusted?
• What searches should we perform?

Almost everything in this file is simple data.
There are NO complicated functions here.

This makes it easy to improve the app later.
"""

# =========================================================
# Topic Categories
# =========================================================
#
# Imagine a librarian sorting books into shelves.
#
# Instead of putting every keyword into one huge list,
# we organize them into categories.
#
# This makes the app smarter because later we can say:
#
# "This video is mostly about Diplomacy."
#
# instead of
#
# "This video matched 7 random keywords."
#

TOPIC_KEYWORDS = {

    "Conflict": [
        "war",
        "military",
        "missile",
        "drone",
        "artillery",
        "airstrike",
        "combat",
        "troops",
        "battle",
        "offensive",
        "defense",
        "invasion",
        "strike",
        "shelling",
        "frontline",
        "clashes",
        "bombing",
        "air raid",
        "ceasefire",
        "occupation"
    ],

    "Diplomacy": [
        "summit",
        "meeting",
        "foreign minister",
        "president",
        "prime minister",
        "sanctions",
        "treaty",
        "negotiations",
        "embassy",
        "united nations",
        "nato",
        "talks",
        "peace talks",
        "diplomatic",
        "envoy",
        "peace deal",
        "ceasefire",
        "negotiations",
        "bilateral",
        "multilateral",
        "state visit"
    ],

    "Security": [
        "intelligence",
        "espionage",
        "cyber",
        "cyberattack",
        "terrorism",
        "border",
        "surveillance",
        "security",
        "hack",
        "breach",
        "ransomware",
        "cybersecurity",
        "vulnerability",
        "data leak",
        "spy",
        "intelligence agency"
    ],

    "Crime": [
        "organized crime",
        "cartel",
        "gang",
        "trafficking",
        "smuggling",
        "arrest",
        "raid",
        "investigation",
        "fraud",
        "murder",
        "shooting",
        "robbery",
        "kidnapping",
        "drug bust",
        "money laundering",
        "homicide",
        "theft"
    ],

    "Disaster": [
        "earthquake",
        "wildfire",
        "flood",
        "hurricane",
        "cyclone",
        "volcano",
        "tsunami",
        "evacuation",
        "emergency",
        "storm",
        "blizzard",
        "heatwave",
        "landslide",
        "storm surge",
        "wildfire smoke",
        "evacuation order"
    ]
}


# =========================================================
# Trusted News Channels
# =========================================================
#
# These channels are generally known for publishing
# frequent news coverage.
#
# IMPORTANT:
# Being in this list DOES NOT mean the app assumes
# every video is correct.
#
# It only means we give these channels a small bonus
# because they regularly report current events.
#

TRUSTED_CHANNELS = [

    "Reuters",

    "Associated Press",

    "BBC News",

    "CBC News",

    "CTV News",

    "Global News",

    "Al Jazeera English",

    "France 24 English",

    "DW News",

    "Sky News"
]


# =========================================================
# Broad Search Queries
# =========================================================
#
# These are intentionally broad.
#
# Why?
#
# Because today's important news might be very different
# from tomorrow's.
#
# Instead of searching only for one conflict,
# we search for many kinds of news.
#
# Later the ranking system will decide
# which videos deserve the highest scores.
#

SEARCH_QUERIES = [

    "breaking news",

    "world news",

    "international news",

    "live press conference",

    "military update",

    "conflict update",

    "government briefing",

    "security update",

    "police operation",

    "organized crime",

    "cyber security",

    "natural disaster",

    "border security",

    "foreign affairs",

    "international relations"
]


# =========================================================
# Maximum Search Results
# =========================================================
#
# Bigger number:
#     More videos to examine.
#
# Smaller number:
#     Faster searches.
#
# Around 20-30 is a good starting point.
#

MAX_RESULTS_PER_QUERY = 20
