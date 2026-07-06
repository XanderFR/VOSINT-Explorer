"""
=========================================================
VOSINT-Explorer - search.py
=========================================================

This file is the "collector" of the application.

Think of it like a robot librarian.

It walks through YouTube and collects videos
that might be useful for an intelligence-style feed.

BUT IMPORTANT:

This file does NOT decide what is important.

It only:
• finds videos
• extracts information
• puts videos into Video objects

Then ranking.py will decide what matters most.
"""

import yt_dlp

from datetime import datetime

from models import Video
from taxonomy import (
    SEARCH_QUERIES,
    MAX_RESULTS_PER_QUERY,
)

from ranking import rank_videos


# =========================================================
# Helper Function: Is this video recent enough?
# =========================================================
#
# We only want videos within the user-selected time window.
#
# Example:
# If hours_back = 24
# → only videos from last 24 hours should be kept
#
# If hours_back = 48
# → we allow older videos
# =========================================================

def is_recent(upload_date, hours_back):

    # -----------------------------------------------------
    # If we don't know the upload date,
    # we assume it is NOT safe to include it.
    #
    # Why?
    # In intelligence-style filtering,
    # unknown data is risky.
    # -----------------------------------------------------

    if not upload_date:
        return False

    # -----------------------------------------------------
    # YouTube gives dates like:
    # "20260702"
    #
    # That means:
    # YYYYMMDD
    #
    # We convert it into a real date object.
    # -----------------------------------------------------

    try:
        video_date = datetime.strptime(upload_date, "%Y%m%d")
    except:
        # If the format is broken, we ignore the video.
        return False

    now = datetime.now()

    # How many hours old is this video?
    age_seconds = (now - video_date).total_seconds()

    # Convert user setting into seconds
    max_age_seconds = hours_back * 3600

    # Keep only videos inside the allowed window
    return age_seconds <= max_age_seconds


# =========================================================
# Main Function: search_videos
# =========================================================
#
# This is the main engine of the system.
#
# It:
#
# 1. Uses search queries from taxonomy.py
# 2. Pulls videos from YouTube
# 3. Extracts useful metadata
# 4. Converts raw data into Video objects
# 5. Filters by time window
# 6. Removes duplicates
# 7. Sends everything to ranking.py
# =========================================================

def search_videos(hours_back):

    # This will store ALL videos found across searches
    all_videos = []

    # -----------------------------------------------------
    # STEP 1: Loop through search queries
    # -----------------------------------------------------
    #
    # Example queries:
    # - "breaking news"
    # - "military update"
    # - "government briefing"
    # -----------------------------------------------------

    for query in SEARCH_QUERIES:

        # Build YouTube search string
        search_text = f"ytsearch{MAX_RESULTS_PER_QUERY}:{query}"

        # yt_dlp settings
        #
        # quiet = less terminal noise
        # skip_download = we only want metadata
        ydl_opts = {
            "quiet": True,
            "skip_download": True
        }

        # -------------------------------------------------
        # STEP 2: Ask YouTube for results
        # -------------------------------------------------

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:

            try:
                result = ydl.extract_info(search_text, download=False)
            except Exception:
                # If YouTube fails, skip this query safely
                continue

            # If nothing comes back, skip
            if not result or "entries" not in result:
                continue

            # -------------------------------------------------
            # STEP 3: Process each video result
            # -------------------------------------------------

            for entry in result["entries"]:

                # Check the video metadata for a language field
                language = entry.get("language")

                # English filter (basic version)
                if language and language != "en":
                    # Skip current entry in video list and move on to the next one
                    continue

                if not entry:
                    # Skip current entry in video list and move on to the next one
                    continue

                # -------------------------------------------------
                # Extract video details safely
                # -------------------------------------------------

                title = entry.get("title") or "No title"
                channel = entry.get("uploader") or "Unknown channel"
                url = entry.get("webpage_url") or ""
                description = entry.get("description") or ""

                views = entry.get("view_count") or 0
                likes = entry.get("like_count") or 0
                duration = entry.get("duration") or 0
                upload_date = entry.get("upload_date")

                # -------------------------------------------------
                # STEP 4: Create Video object
                # -------------------------------------------------
                #
                # We convert raw YouTube data into a clean object.
                # -------------------------------------------------

                video = Video(
                    title=title,
                    channel=channel,
                    url=url,
                    description=description,
                    views=views,
                    likes=likes,
                    duration=duration,
                    upload_date=upload_date
                )

                # -------------------------------------------------
                # STEP 5: Time filtering (IMPORTANT)
                # -------------------------------------------------
                #
                # We only keep videos inside the selected time range.
                # -------------------------------------------------

                if not is_recent(video.upload_date, hours_back):
                    # Skip current entry in video list and move on to the next one
                    continue

                # -------------------------------------------------
                # STEP 6: Add to collection
                # -------------------------------------------------
                # Add video to all_videos list if it is recent and English
                all_videos.append(video)

    # ---------------------------------------------------------
    # STEP 7: Remove duplicates
    # ---------------------------------------------------------
    #
    # Sometimes the same video appears multiple times
    # from different search queries.
    #
    # We use the URL as a unique ID.
    # ---------------------------------------------------------

    # If multiple search queries yielded the same video url, they would only make for one entry here
    unique_map = {}

    # Go through the video collection. If url is new, add it's associated video. If url is already present, no change.
    for video in all_videos:
        unique_map[video.url] = video

    # Turn video metadata dictionary into a list
    all_videos = list(unique_map.values())

    # ---------------------------------------------------------
    # STEP 8: Rank videos
    # ---------------------------------------------------------
    #
    # ranking.py decides which videos are most important.
    # ---------------------------------------------------------

    ranked_videos = rank_videos(all_videos)

    # ---------------------------------------------------------
    # STEP 9: Return final ranked list
    # ---------------------------------------------------------

    return ranked_videos