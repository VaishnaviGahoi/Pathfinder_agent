import google.generativeai as genai
import json
import os
import sys
import io

# Fix for Windows emoji support
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# --- CONFIGURATION ---
# 🔑 PASTE YOUR API KEY HERE
GOOGLE_API_KEY = "PASTE_YOUR_API_KEY_HERE"
genai.configure(api_key=GOOGLE_API_KEY)

class BrieferAgent:
    def __init__(self):
        self.profile_file = "user_profile.json"
        self.course_file = "learning_results.json"
        self.job_file = "career_results.json"

    def load_json(self, filename):
        if os.path.exists(filename):
            with open(filename, "r") as f:
                return json.load(f)
        return []

    def generate_brief(self):
        print("\n🧠 Reading all your files...")
        profile = self.load_json(self.profile_file)
        courses = self.load_json(self.course_file)
        jobs = self.load_json(self.job_file)

        if not profile:
            print("❌ Error: Profile missing. Run profile_manager.py first.")
            return

        print("✨ Asking Gemini to write your report... (this may take a few seconds)")

        # We construct a prompt for Gemini giving it all the data we found
        prompt = f"""
        You are a professional Career Coach AI. 
        Here is the profile of your student:
        Name: {profile.get('name')}
        Goal: {profile.get('career_goal')}
        Graduation: {profile.get('graduation_year')}
        
        Here are the course links we found for them:
        {json.dumps(courses)}

        Here are the job opportunities we found:
        {json.dumps(jobs)}

        TASK:
        Write a concise, encouraging, and professional "Daily Career Brief" for this student.
        1. Start with a friendly greeting using their name.
        2. Summarize the top 2 best courses they should take immediately.
        3. Highlight the most relevant job opportunity.
        4. End with a motivating quote related to learning or success.
        
        Keep it short (under 200 words) and easy to read.
        """

        try:
            # Using the specific model from your available list
            model = genai.GenerativeModel('gemini-2.0-flash')
            response = model.generate_content(prompt)

            print("\n" + "="*40)
            print("     YOUR DAILY CAREER BRIEF     ")
            print("="*40 + "\n")
            print(response.text)
            print("\n" + "="*40)
            
        except Exception as e:
            print(f"\n❌ Error talking to Gemini: {e}")

if __name__ == "__main__":
    agent = BrieferAgent()
    agent.generate_brief()