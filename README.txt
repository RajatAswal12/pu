FAKE NEWS DETECTOR - MINI PROJECT
=================================

Technologies:
- Python 3
- Tkinter
- SQLite (Python sqlite3 module)

No third-party packages are required.

FILES
-----
main.py       Main Tkinter desktop application
database.py   SQLite database operations
detector.py   Rule-based news text analysis
fake_news.db  Automatically created on first run

HOW TO RUN ON WINDOWS / VS CODE
-------------------------------
1. Install Python 3 from https://www.python.org/downloads/
2. During installation, select "Add Python to PATH".
3. Open this folder in VS Code.
4. Open Terminal > New Terminal.
5. Run:

   python --version

6. Run the application:

   python main.py

The database file fake_news.db is created automatically in this folder.

HOW THE DETECTOR WORKS
----------------------
This educational prototype checks predefined suspicious phrases and reporting
phrases, then calculates a simple score. It returns one of:
- Potentially Fake
- Looks More Reliable
- Needs Verification

IMPORTANT LIMITATION
--------------------
This is NOT a professional fact-checking system. It does not access news sources,
verify claims, or understand the full context of an article. Its rule-based output
is only an initial indication and may be wrong. Always verify important news
through reliable independent sources.

DATABASE
--------
Table: news_history
Fields: id, headline, content, prediction, analysis_date, analysis_time

All prediction records are stored locally in fake_news.db.
No internet connection is needed after Python is installed.
