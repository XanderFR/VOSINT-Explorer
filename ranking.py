"""
=========================================================
VOSINT-Explorer - ranking.py
=========================================================

This file is the "judge" of the application.

Imagine we have found 50 YouTube videos.

Some are probably very interesting.

Some are probably not.

How do we decide?

This file gives every video a score.

Higher score = more likely to be interesting.

IMPORTANT

This file DOES NOT decide whether a video is true.

It only tries to answer:

"Would an intelligence analyst probably want
to spend a few minutes watching this video?"

That is a much safer and more realistic goal.
"""

import math
from datetime import datetime

from taxonomy import (
    TOPIC_KEYWORDS,
    TRUSTED_CHANNELS,
)

# --------------------------------------------------------
# Ask the computer:
#
# "What year is it?"
#
# We will use this later.
# --------------------------------------------------------

CURRENT_YEAR = datetime.now().year


# ========================================================
# Recent Upload Score
# ========================================================
#
# News gets old very quickly.
#
# A video uploaded today is usually much more
# valuable than a video uploaded two years ago.
#
# This function rewards newer videos.
# ========================================================

def score_recency(upload_date):

    # Sometimes YouTube does not give us
    # an upload date.
    #
    # If that happens,
    # we simply give zero points.

    if not upload_date:
        return 0

    # Example upload date:
    #
    # 20260702
    #
    # We only need the year.
    year = int(upload_date[:4])

    # Uploaded this year.
    if year == CURRENT_YEAR:
        return 5

    # Uploaded last year.
    if year == CURRENT_YEAR - 1:
        return 3

    # Older.
    return 0


# ========================================================
# Trusted Channel Score
# ========================================================
#
# We give a SMALL bonus to channels that
# regularly publish news.
#
# This is NOT saying they are always correct.
#
# It simply means they are often useful
# starting points.
# ========================================================

def score_channel(channel_name):

    if channel_name in TRUSTED_CHANNELS:
        return 5

    return 0


# ========================================================
# Keyword Score
# ========================================================
#
# This function looks inside:
#
# • title
# • description
#
# and counts how many topic words appear.
#
# Example:
#
# "military"
#
# "summit"
#
# "cartel"
#
# Every match adds points.
# ========================================================

def score_keywords(title, description):

    # Put both pieces of text together.

    text = (title + " " + description).lower()

    score = 0

    # Look through every topic.

    for category in TOPIC_KEYWORDS:

        # Look through every keyword.

        for keyword in TOPIC_KEYWORDS[category]:

            # If we found it,
            # add one point.

            if keyword.lower() in text:
                score += 1

    return score


# ========================================================
# Topic Diversity Score
# ========================================================
#
# Imagine two videos.
#
# Video A:
#
# only mentions "war"
#
# Video B:
#
# mentions:
#
# war
# sanctions
# NATO
# president
#
# Video B probably covers
# a broader event.
#
# We reward videos that match
# several categories.
# ========================================================

def score_topic_diversity(title, description):

    text = (title + " " + description).lower()

    # Score variable whose value will be based on the number of matching keywords
    matched_categories = 0

    # For loop that goes through Conflict, Diplomacy, Security, Crime, and Disaster categories in TOPIC_KEYWORDS
    for category in TOPIC_KEYWORDS:

        # Boolean variable linked to whether a keyword from taxonomy.py exists in video title and description or not
        found = False

        # For loop that goes through the keyword list in each category
        for keyword in TOPIC_KEYWORDS[category]:

            # If a keyword was found in the text
            if keyword.lower() in text:
                # Signal that a keyword was found
                found = True
                break

        # If a keyword from taxonomy.py was found in the text
        if found:
            # Add a point to matched_categories
            matched_categories += 1

    return matched_categories * 2


# ========================================================
# Popularity Score
# ========================================================
#
# Views are useful...
#
# BUT
#
# We don't want huge channels
# to completely dominate.
#
# So instead of using raw views,
# we use logarithms.
#
# Don't worry about the math.
#
# Think of it as:
#
# "Shrink giant numbers
# into more reasonable numbers."
# ========================================================

def score_views(views):

    return math.log10(views + 1)


# ========================================================
# Final Score
# ========================================================
#
# This is the "head judge."
#
# It asks all the smaller judges
# for their opinions.
#
# Then it adds everything together.
# ========================================================

def calculate_score(video):

    total = 0
    explanation_parts = []   # NEW

    # Recency
    rec = score_recency(video.upload_date)
    total += rec
    explanation_parts.append(f"Recency: +{rec}")

    # Channel
    ch = score_channel(video.channel)
    total += ch
    explanation_parts.append(f"Trusted channel: +{ch}")

    # Keywords
    kw = score_keywords(video.title, video.description)
    total += kw
    explanation_parts.append(f"Keywords: +{kw}")

    # Diversity
    div = score_topic_diversity(video.title, video.description)
    total += div
    explanation_parts.append(f"Diversity: +{div}")

    # Views
    vw = score_views(video.views)
    total += vw
    explanation_parts.append(f"Popularity: +{round(vw,2)}")

    video.explanation = " | ".join(explanation_parts)

    return round(total, 2)

def assign_topic_tag(video):
    """
    This function looks at the video text and decides
    what topic it belongs to (like a simple label maker).
    """

    text = (video.title + " " + video.description).lower()

    # Default topic category if video doesn't belong to Conflict, Diplomacy, Security, Crime, or Disaster categories
    best_match = "Unknown"

    # This variable acts like the Top Score whose value depends on the number of keyword occurrences in a given category
    # that appear in the title and description text. The category with the largest number of keyword hits is the one
    # that become associated with a given video. It starts at zero with category "Unknown" as the defaults.
    # One keyword hit in the Conflict category changes the video category to Conflict, and it will stay that way unless
    # there are more keyword hits from the other remaining categories.
    max_hits = 0

    # For loop that traverses through Conflict, Diplomacy, Security, Crime, Disaster and their keyword lists
    for category, keywords in TOPIC_KEYWORDS.items():

        # Begin with the video title and description text as having no keywords in common with taxonomy.py
        # Score variable, but not The Top Score variable
        hits = 0

        # For loop that goes through the keyword lists and checks if they are in the title and description text
        for keyword in keywords:
            if keyword.lower() in text:
                hits += 1

        # If block that checks if the total keyword hits for one category beats the Top Score of another category
        if hits > max_hits:
            # If hits has a higher score value than max_hits, the value of hits becomes the new Top Score
            max_hits = hits
            # The category with the highest score gets crowned "best_match"
            best_match = category

    return best_match


# ========================================================
# Ranking Function
# ========================================================
#
# This function receives a LIST
# of Video objects.
#
# Example:
#
# [video1, video2, video3]
#
# It calculates every score,
# then sorts the list
# from highest score
# to lowest score.
# ========================================================

def rank_videos(videos):

    # Go through every video.

    for video in videos:

        # Calculate the score.

        video.score = calculate_score(video)

        video.category = assign_topic_tag(video)  # NEW LINE

    # Sort the list.

    videos.sort(

        key=lambda video: video.score,

        reverse=True

    )

    # Give back the finished list.

    return videos