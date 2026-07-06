"""
=========================================================
VOSINT-Explorer - app.py (OSINT Dashboard Version)
=========================================================

This is the main screen of your application.

Think of this file like the front desk of a building:

When a user arrives, this file:
• welcomes them
• shows loading progress
• displays results
• lets them click and explore videos

IMPORTANT IDEA:

We NEVER make the user wait too long
before seeing something useful.

Instead, we show early results quickly,
then improve them in the background.
"""

import streamlit as st
import time

# We import our own project files
from search import search_videos
from taxonomy import TRUSTED_CHANNELS
from organize import organize_videos


# ---------------------------------------------------------
# Page setup (this is the app "title screen")
# ---------------------------------------------------------

st.set_page_config(
    page_title="VOSINT-Explorer",
    page_icon="🛰️",
    layout="wide"
)

st.title("🛰️ VOSINT-Explorer")
st.subheader("Open-Source Video Intelligence Dashboard")

st.write("""
This tool scans recent public YouTube videos and highlights
content that may be relevant to world events such as:

• conflicts
• diplomacy
• security incidents
• crimes
• disasters
• major news events

The system first shows quick results,
then improves ranking in the background.
""")

st.divider()


# ---------------------------------------------------------
# SESSION STATE (IMPORTANT CONCEPT)
# ---------------------------------------------------------
#
# Streamlit refreshes the page every time you click something.
#
# So we need a way to "remember" things.
#
# session_state is like a memory box for the app.
# ---------------------------------------------------------

if "videos" not in st.session_state:
    st.session_state.videos = []

if "loaded" not in st.session_state:
    st.session_state.loaded = False

# ---------------------------------------------------------
# TIME RANGE SLIDER
# ---------------------------------------------------------
#
# This lets the user choose how far back we search.
#
# Smaller number = faster search
# Larger number = more complete search
# ---------------------------------------------------------

hours_back = st.slider(
    "How many hours back should we search?",
    min_value=1,
    max_value=48,
    value=24
)

# ---------------------------------------------------------
# STEP 1: LOAD BUTTON (keeps app fast)
# ---------------------------------------------------------
#
# We do NOT automatically start heavy searching.
#
# Instead, user clicks a button.
#
# This prevents slow startup times.
# ---------------------------------------------------------

if st.button("🔍 Run OSINT Feed Scan"):

    # -----------------------------------------------------
    # Show loading message immediately
    # -----------------------------------------------------

    with st.spinner("Scanning recent YouTube videos..."):
        time.sleep(0.5)  # tiny delay so spinner is visible

        # -------------------------------------------------
        # Step 1: collect + rank videos
        # -------------------------------------------------
        #
        # This is the ONLY heavy operation at first load.
        # -------------------------------------------------

        # We pass the slider value into the search function
        videos = search_videos(hours_back)

        # Save results in memory so UI can reuse them
        st.session_state.videos = videos
        st.session_state.loaded = True


# ---------------------------------------------------------
# STEP 2: DISPLAY EARLY FEED (FAST VISIBILITY)
# ---------------------------------------------------------
#
# Even if loading is not finished,
# we always try to show something.
# ---------------------------------------------------------

if st.session_state.loaded:

    videos = st.session_state.videos

    grouped_videos = organize_videos(videos)

    displayed_count = sum(
        len(grouped_videos[category])
        for category in ["Conflict", "Diplomacy", "Security", "Crime", "Disaster"]
    )

    st.success(f"Loaded {displayed_count} categorized videos")

    st.divider()

    # -----------------------------------------------------
    # STEP 3: SIMPLE "EVENT VIEW"
    # -----------------------------------------------------
    #
    # For MVP:
    # We are NOT doing full clustering yet.
    #
    # Instead, we simulate grouping by category keywords.
    # -----------------------------------------------------

    st.header("📡 Video Intelligence Feed")

    CATEGORIES = ["Conflict", "Diplomacy", "Security", "Crime", "Disaster"]

    for category in CATEGORIES:

        category_videos = grouped_videos.get(category, [])

        with st.expander(f"{category} ({len(category_videos)})"):

            if not category_videos:
                st.write("No videos in this category.")
                continue

            videos_to_show = 10

            if st.button(f"Show all {category} videos", key=f"btn_{category}"):
                videos_to_show = len(category_videos)

            for video in category_videos[:videos_to_show]:

                # -------------------------------------------------
                # Each individual video gets its own expander.
                #
                # This keeps the dashboard clean because
                # videos stay collapsed until the user
                # wants to inspect one.
                # -------------------------------------------------

                with st.expander(video.title):

                    st.write("**Channel:**", video.channel)
                    st.write("**Views:**", video.views)
                    st.write("**Score:**", video.score)

                    st.write("### Why this video was selected")

                    st.write(video.explanation)

                    if video.url:
                        st.video(video.url)

    st.divider()

    # -----------------------------------------------------
    # STEP 4: SIMPLE "SUMMARY PANEL"
    # -----------------------------------------------------
    #
    # This is your "OSINT dashboard idea"
    # in its simplest form.
    # -----------------------------------------------------

    st.header("📊 Quick Intelligence Summary")

    if grouped_videos:

        conflict_count = len(grouped_videos["Conflict"])
        diplomacy_count = len(grouped_videos["Diplomacy"])
        security_count = len(grouped_videos["Security"])
        crime_count = len(grouped_videos["Crime"])
        disaster_count = len(grouped_videos["Disaster"])

        trusted_count = sum(v.channel in TRUSTED_CHANNELS for v in videos)

        st.write(f"""
        • Videos displayed: **{displayed_count}**  
        • Conflict-related: **{conflict_count}**  
        • Diplomacy-related: **{diplomacy_count}**  
        • Security-related: **{security_count}**  
        • Crime-related: **{crime_count}**  
        • Disaster-related: **{disaster_count}**  
        • Trusted news sources: **{trusted_count}**
        """)

    else:
        st.write("No data available yet.")

else:

    # -----------------------------------------------------
    # STEP 0: BEFORE ANY SCAN
    # -----------------------------------------------------
    #
    # This is what user sees when app first opens.
    # -----------------------------------------------------

    st.info("Click 'Run OSINT Feed Scan' to begin analysis.")

    st.write("""
    This system will:
    • search recent YouTube videos
    • rank them by relevance
    • display a structured intelligence-style feed
    """)