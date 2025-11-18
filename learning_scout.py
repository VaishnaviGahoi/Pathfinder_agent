import json
import os
import sys
import io
from duckduckgo_search import DDGS

# Fix for Windows emoji support
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

class LearningScout:
    def __init__(self):
        self.profile_file = "user_profile.json"
        self.results_file = "learning_results.json"

    def get_profile(self):
        """Reads the user's profile from memory."""
        if not os.path.exists(self.profile_file):
            print("❌ No profile found! Please run profile_manager.py first.")
            return None
        with open(self.profile_file, "r") as f:
            return json.load(f)

    def search_for_courses(self):
        profile = self.get_profile()
        if not profile:
            return

        skills_to_learn = profile.get('learning_goals', [])
        print(f"\n🔍 Looking for resources for: {', '.join(skills_to_learn)}...")

        all_results = []
        
        # Try to search online
        try:
            with DDGS() as ddgs:
                for skill in skills_to_learn:
                    print(f"   ... Searching web for '{skill}'...")
                    query = f"best free {skill} course for beginners 2025"
                    # Updated search call to be more robust
                    results = list(ddgs.text(query, max_results=3))
                    
                    for r in results:
                        all_results.append({
                            "topic": skill,
                            "title": r['title'],
                            "link": r['href'],
                            "summary": r['body']
                        })
        except Exception as e:
            print(f"⚠️ Connection hiccup: {e}")

        # --- FALLBACK MODE (Plan B) ---
        # If the web search got blocked or found nothing, we use this backup list
        # so your agent always has something to show.
        if len(all_results) == 0:
            print("\n⚠️ Search yielded 0 results (likely rate-limited). Using Backup Database.")
            all_results = self.get_backup_data(skills_to_learn)

        self.save_results(all_results)

    def get_backup_data(self, skills):
        """Provides reliable links when live search fails."""
        backup_db = [
            {"topic": "generic", "title": "FreeCodeCamp (All Topics)", "link": "https://www.freecodecamp.org/", "summary": "Learn to code for free."},
            {"topic": "ml", "title": "Google Machine Learning Crash Course", "link": "https://developers.google.com/machine-learning/crash-course", "summary": "Google's fast-paced, practical introduction to machine learning."},
            {"topic": "dsa", "title": "Algorithms Specialization (Coursera)", "link": "https://www.coursera.org/specializations/algorithms", "summary": "Learn Algorithms through programming and advance your software engineering career."},
            {"topic": "python", "title": "Automate the Boring Stuff with Python", "link": "https://automatetheboringstuff.com/", "summary": "Practical programming for total beginners."},
            {"topic": "sql", "title": "SQLZoo", "link": "https://sqlzoo.net/", "summary": "Interactive SQL tutorials."}
        ]
        # Return items that match the requested skills, or generic ones
        return [item for item in backup_db if any(s.lower() in item['topic'] for s in skills) or item['topic'] == "generic"]

    def save_results(self, results):
        with open(self.results_file, "w") as f:
            json.dump(results, f, indent=4)
        print(f"\n✅ Saved {len(results)} resources to {self.results_file}")

if __name__ == "__main__":
    agent = LearningScout()
    agent.search_for_courses()