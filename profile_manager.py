import google.generativeai as genai
import json
import os
import sys
import io

# --- FIX FOR WINDOWS EMOJI ERROR ---
# This forces the terminal to understand emojis like 👋 and 💾
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# --- CONFIGURATION ---
# Paste your API key here
GOOGLE_API_KEY = "PASTE_YOUR_API_KEY_HERE"
genai.configure(api_key=GOOGLE_API_KEY)

class ProfileManager:
    def __init__(self):
        self.file_name = "user_profile.json"
        self.profile = {}

    def load_profile(self):
        """Checks if a profile already exists."""
        if os.path.exists(self.file_name):
            with open(self.file_name, "r") as f:
                self.profile = json.load(f)
            print("\n✅ Welcome back! I found your existing profile.")
            return True
        return False

    def create_profile(self):
        """Interviews the user to build a new profile."""
        print("\n👋 Hi! I'm your Career Pathfinder Agent.")
        print("I need to know a bit about you to find the best opportunities.\n")

        # Asking the user for their details
        self.profile['name'] = input("1. What is your name? ")
        self.profile['career_goal'] = input("2. What is your target job role? (e.g., Data Analyst, UX Designer): ")
        self.profile['graduation_year'] = input("3. When do you graduate? (e.g., 2026): ")
        
        print("\n4. What key skills do you ALREADY have? (separate with commas)")
        skills_input = input("   (e.g., Python, SQL, Excel): ")
        self.profile['current_skills'] = [s.strip() for s in skills_input.split(',')]

        print("\n5. What skills do you WANT to learn? (separate with commas)")
        learn_input = input("   (e.g., Tableau, PowerBI, Machine Learning): ")
        self.profile['learning_goals'] = [s.strip() for s in learn_input.split(',')]

        self.save_profile()

    def save_profile(self):
        """Saves the profile to a file (Long-term Memory)."""
        with open(self.file_name, "w") as f:
            json.dump(self.profile, f, indent=4)
        print(f"\n💾 Profile saved successfully to {self.file_name}!")

    def get_profile(self):
        return self.profile

# --- TEST RUN ---
if __name__ == "__main__":
    agent = ProfileManager()
    
    # If no profile exists, create one. Otherwise, just show it.
    if not agent.load_profile():
        agent.create_profile()
    else:
        print(f"Current Goal: {agent.profile.get('career_goal')}")