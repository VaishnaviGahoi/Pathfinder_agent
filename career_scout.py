import json
import os
import sys
import io
from duckduckgo_search import DDGS

# Fix for Windows emoji support
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

class CareerScout:
    def __init__(self):
        self.profile_file = "user_profile.json"
        self.results_file = "career_results.json"

    def search_for_jobs(self):
        if not os.path.exists(self.profile_file):
            print("❌ No profile found! Please run profile_manager.py first.")
            return
        
        with open(self.profile_file, "r") as f:
            profile = json.load(f)

        role = profile.get('career_goal', 'General')
        year = profile.get('graduation_year', '2026')
        print(f"\n💼 Looking for {role} roles for {year} graduates...")

        all_jobs = []
        
        # 1. Try Live Search
        try:
            with DDGS() as ddgs:
                # We look for specifically "entry level" and "intern" roles
                query = f"entry level {role} jobs for new graduates {year} remote"
                print(f"   ... Searching web: {query}")
                results = list(ddgs.text(query, max_results=4))
                
                for r in results:
                    all_jobs.append({
                        "role": role,
                        "title": r['title'],
                        "link": r['href'],
                        "summary": r['body']
                    })
        except Exception as e:
            print(f"⚠️ Connection hiccup: {e}")

        # 2. Backup Mode (Plan B)
        # If we found nothing (or search failed), use these example "Placeholder" jobs
        # so the agent always has data to show in the final report.
        if len(all_jobs) == 0:
            print("\n⚠️ No live jobs found (or blocked). Using Backup Examples.")
            all_jobs = [
                {"role": role, "title": f"Junior {role} (Remote) - Example Corp", "link": "https://www.linkedin.com/jobs/", "summary": f"Great entry level position for a {role}. Ideal for recent graduates."},
                {"role": role, "title": f"{role} Intern - Summer 2025", "link": "https://www.indeed.com/", "summary": "Internship opportunity for students graduating in 2026."},
                {"role": role, "title": "Associate Tech Fellow", "link": "https://www.glassdoor.com/", "summary": "Rotational program for new grads."}
            ]

        self.save_results(all_jobs)

    def save_results(self, results):
        with open(self.results_file, "w") as f:
            json.dump(results, f, indent=4)
        print(f"\n✅ Saved {len(results)} job opportunities to {self.results_file}")

if __name__ == "__main__":
    agent = CareerScout()
    agent.search_for_jobs()