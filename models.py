"""
=========================================================
VOSINT-Explorer - models.py
=========================================================

This file defines the "objects" used by our program.

Think of an object as a container.

Imagine a lunchbox.

A lunchbox can hold:

• a sandwich
• an apple
• a juice box

A Video object works the same way.

Instead of food, it holds information about ONE YouTube video.

For example:

• title
• channel
• description
• views
• upload date
• score

Whenever our program finds a video, we will put all of
its information inside one Video object.

This makes the rest of the project MUCH easier to read.
"""

# --------------------------------------------------------
# dataclass is a helper built into Python.
#
# It automatically creates useful code for us.
#
# Without a dataclass we would have to write lots of
# repetitive code ourselves.
#
# Think of it like using a cookie cutter instead of
# cutting every cookie by hand.
# --------------------------------------------------------

from dataclasses import dataclass


# --------------------------------------------------------
# Optional means:
#
# "This value might exist...
#  or it might not."
#
# Example:
#
# Some YouTube videos have a description.
#
# Some do not.
#
# Optional lets Python know that this is okay.
# --------------------------------------------------------

from typing import Optional


# ========================================================
# Video Object
# ========================================================
#
# The @dataclass line tells Python:
#
# "Please automatically build a nice class for me."
#
# Don't worry if the @ symbol looks strange.
#
# You'll see decorators (things that start with @)
# many times as you learn Python.
#
# For now just remember:
#
# @dataclass makes creating objects much easier.
# ========================================================

@dataclass
class Video:

    # ----------------------------------------------------
    # Every Video object has these pieces of information.
    #
    # Think of them like blanks on a baseball card.
    #
    # Every baseball card has:
    #
    # Name
    # Team
    # Position
    #
    # Every Video object has:
    #
    # title
    # channel
    # description
    # etc.
    # ----------------------------------------------------

    # The video's title.
    title: str

    # The YouTube channel that uploaded it.
    channel: str

    # The video's web address.
    url: str

    # A short summary written by the uploader.
    description: str

    # Number of people who watched it.
    views: int

    # Number of likes.
    likes: int

    # Length of the video in seconds.
    duration: int

    # Upload date.
    #
    # Example:
    #
    # "20260703"
    #
    # Sometimes YouTube might not give us this value,
    # so Optional lets it be empty.
    upload_date: Optional[str]

    # When our ranking system scores a video,
    # the score will be stored here.
    #
    # New videos start with a score of 0.
    score: float = 0.0

    # Later we will figure out what topic
    # the video belongs to.
    #
    # Examples:
    #
    # Conflict
    # Diplomacy
    # Crime
    #
    # We don't know yet,
    # so we start with "Unknown".
    category: str = "Unknown"

    # We also want to remember WHY
    # the video received its score.
    #
    # Example:
    #
    # "Recent upload"
    # "Trusted news source"
    # "Conflict keywords detected"
    #
    # We don't know this yet,
    # so we leave it empty.
    explanation: str = ""


# ========================================================
# Why use a Video object?
# ========================================================
#
# Without this class:
#
# video["title"]
# video["channel"]
# video["views"]
#
# With this class:
#
# video.title
# video.channel
# video.views
#
# Most programmers find the second style
# much easier to read.
#
# It also helps PyCharm give better
# auto-complete suggestions.
# ========================================================