"""
=========================================================
VOSINT-Explorer - organize.py
=========================================================

This file takes all ranked videos and sorts them
into neat category folders.

Think of it like sorting mail into boxes:

📦 Conflict box
📦 Diplomacy box
📦 Security box
📦 Crime box
📦 Disaster box
"""

from collections import defaultdict

def organize_videos(videos):
    """
    Takes a list of Video objects and groups them
    by their category.
    """

    grouped = {
        "Conflict": [],
        "Diplomacy": [],
        "Security": [],
        "Crime": [],
        "Disaster": [],
        "Unknown": []
    }

    for video in videos:
        # Get the video category
        category = video.category

        # Safety net in case category is weird
        if category not in grouped:
            category = "Unknown"

        # Put the video into one of the 6 video lists from the "grouped" dictionary above
        grouped[category].append(video)

    return grouped