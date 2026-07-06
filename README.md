# VOSINT-Explorer (Video Open-Source Intelligence Explorer)

A web-based OSINT-style dashboard that collects, filters, and ranks recent YouTube videos related to global events such as conflicts, diplomacy, security incidents, disasters, and major news developments.

The system is designed to simulate how an intelligence analyst might rapidly scan open-source video content for relevant situational awareness.

**Original idea and design:** Alexander Dave Flores Respicio  
**Code assistance:** ChatGPT  

---

## Key Features

- **OSINT Video Collection:** Automatically searches YouTube using broad intelligence-style queries (e.g., breaking news, military updates, government briefings).  

- **Time-Based Filtering:** Allows users to define a time window (1–48 hours) to focus only on recent developments.  

- **Multi-Category Intelligence Classification:** Videos are automatically grouped into five operational categories:
  - Conflict
  - Diplomacy
  - Security
  - Crime
  - Disaster

- **Explainable Ranking System:** Scores videos based on recency, keyword relevance, trusted news sources, topic diversity, and popularity signals. Each video includes a transparent scoring breakdown.

- **Structured Intelligence Dashboard:** Displays categorized expandable feeds instead of a single flat list, simulating an analyst-style OSINT workflow.

- **Embedded Video Analysis View:** Each video can be expanded and viewed directly within the dashboard via YouTube embeds.

---

## Supporting Python Scripts

- `app.py`: Main Streamlit dashboard that displays the categorized OSINT feed and user interface.  
- `search.py`: Collects videos from YouTube using yt-dlp, applies time filtering, and removes duplicates.  
- `ranking.py`: Scores and ranks videos using a multi-factor heuristic model (recency, keywords, trusted channels, popularity, and topic diversity).  
- `organize.py`: Groups ranked videos into intelligence categories (Conflict, Diplomacy, Security, Crime, Disaster).  
- `models.py`: Defines the `Video` data structure used throughout the project.  
- `taxonomy.py`: Contains topic keywords, trusted news channels, and search query templates used for discovery and classification.  

---

## Purpose & Impact

This project demonstrates how open-source tools and lightweight ranking systems can be combined to simulate an OSINT-style intelligence triage pipeline with categorized situational awareness feeds.

It is designed to help users explore how analysts might process large volumes of publicly available video content and prioritize relevant information efficiently.

The project also showcases skills in:
- data extraction and parsing  
- ranking and scoring systems  
- modular Python architecture  
- Streamlit-based dashboard design  

---

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.  

**Note:** This project, including its core idea and implementation, was co-created by Alexander Dave Flores Respicio with ChatGPT as an assistant. Please credit the original authors when using or adapting this project.