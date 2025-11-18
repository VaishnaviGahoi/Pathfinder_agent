# Personalized Pathfinder Agent 🧭

A Multi-Agent System that acts as a personal career concierge for students. It automates the daily struggle of finding free learning resources and relevant internships tailored to a specific career goal and graduation date.

## 🏆 Project for Kaggle AI Agents Intensive
**Track:** Concierge Agents

## 🤖 The Agents
This system uses 4 specialized agents working together:
1.  **Profile Manager:** Interviews the user and builds a long-term memory profile (`user_profile.json`).
2.  **Learning Scout:** Uses `duckduckgo-search` to find high-quality free courses for specific skills.
3.  **Career Scout:** Scans the web for entry-level jobs matching the user's graduation year.
4.  **The Briefer:** Uses **Google Gemini 2.0 Flash** to synthesize all data into a daily motivational report.

## 🛠️ Tech Stack
* **Python 3.13**
* **Google Generative AI SDK** (Gemini 2.0 Flash)
* **DuckDuckGo Search** (for web browsing capabilities)

## 🚀 How to Run
1.  Install dependencies: `pip install google-generativeai duckduckgo-search`
2.  Add your API Key in `profile_manager.py` and `briefer.py`.
3.  Run the agents in order:
    ```bash
    python profile_manager.py  # Run once to set up profile
    python learning_scout.py   # Searches for courses
    python career_scout.py     # Searches for jobs
    python briefer.py          # Generates the final report
    ```