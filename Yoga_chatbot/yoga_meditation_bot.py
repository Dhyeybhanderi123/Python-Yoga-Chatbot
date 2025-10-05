"""
Yoga and Meditation Guide Chatbot
A simple chatbot to help users with yoga poses, meditation techniques, and wellness tips
"""

import random
import datetime

class YogaMeditationBot:
    def __init__(self):
        self.user_name = ""
        self.conversation_history = []
        
        # Yoga poses database
        self.yoga_poses = {
            "beginner": [
                {"name": "Mountain Pose (Tadasana)", "benefits": "Improves posture, strengthens thighs and core", "duration": "30-60 seconds"},
                {"name": "Child's Pose (Balasana)", "benefits": "Relieves stress, stretches hips and back", "duration": "1-3 minutes"},
                {"name": "Cat-Cow Pose (Marjaryasana)", "benefits": "Improves spine flexibility, relieves back pain", "duration": "1-2 minutes"},
                {"name": "Downward Dog (Adho Mukha Svanasana)", "benefits": "Strengthens arms and legs, energizes body", "duration": "1-3 minutes"}
            ],
            "intermediate": [
                {"name": "Warrior I (Virabhadrasana I)", "benefits": "Builds strength, improves focus and balance", "duration": "30-60 seconds each side"},
                {"name": "Tree Pose (Vrksasana)", "benefits": "Improves balance and focus, strengthens legs", "duration": "30-60 seconds each side"},
                {"name": "Triangle Pose (Trikonasana)", "benefits": "Stretches legs and torso, improves digestion", "duration": "30-60 seconds each side"},
                {"name": "Bridge Pose (Setu Bandhasana)", "benefits": "Strengthens back, opens chest, reduces anxiety", "duration": "30-60 seconds"}
            ],
            "advanced": [
                {"name": "Crow Pose (Bakasana)", "benefits": "Builds arm strength, improves balance and focus", "duration": "10-30 seconds"},
                {"name": "Headstand (Sirsasana)", "benefits": "Improves circulation, strengthens core and arms", "duration": "1-5 minutes"},
                {"name": "Wheel Pose (Urdhva Dhanurasana)", "benefits": "Opens chest, strengthens back and arms", "duration": "5-15 seconds"},
                {"name": "King Pigeon Pose (Kapotasana)", "benefits": "Deep hip and back stretch, improves flexibility", "duration": "30-60 seconds"}
            ]
        }
        
        # Meditation techniques
        self.meditation_techniques = {
            "breathing": {
                "name": "Breathing Meditation",
                "description": "Focus on your natural breath. Inhale deeply through nose, exhale through mouth.",
                "duration": "5-10 minutes",
                "steps": ["Sit comfortably", "Close your eyes", "Focus on breath", "Count breaths if helpful", "Return focus when mind wanders"]
            },
            "body_scan": {
                "name": "Body Scan Meditation",
                "description": "Systematically focus on different body parts, releasing tension.",
                "duration": "10-20 minutes",
                "steps": ["Lie down comfortably", "Start from toes", "Move attention up through body", "Notice sensations without judgment", "Relax each part"]
            },
            "mindfulness": {
                "name": "Mindfulness Meditation",
                "description": "Be present in the moment, observing thoughts without judgment.",
                "duration": "10-15 minutes",
                "steps": ["Sit quietly", "Observe thoughts", "Don't judge or engage", "Return to present moment", "Practice acceptance"]
            },
            "loving_kindness": {
                "name": "Loving-Kindness Meditation",
                "description": "Cultivate compassion for yourself and others.",
                "duration": "10-15 minutes",
                "steps": ["Think of someone you love", "Send positive wishes", "Extend to yourself", "Extend to others", "Include all beings"]
            }
        }
        
        # Wellness tips
        self.wellness_tips = [
            "Drink at least 8 glasses of water daily for optimal hydration.",
            "Practice gratitude - write down 3 things you're grateful for each day.",
            "Get 7-9 hours of sleep for proper recovery and mental health.",
            "Take short breaks every hour to stretch and move your body.",
            "Spend time in nature - even 20 minutes can reduce stress levels.",
            "Practice deep breathing exercises when feeling stressed.",
            "Limit screen time before bed for better sleep quality.",
            "Eat mindfully - focus on your food without distractions.",
            "Connect with loved ones regularly for emotional wellbeing.",
            "Start your day with a positive affirmation or intention."
        ]
        
    def greet(self):
        """Greet the user and get their name"""
        hour = datetime.datetime.now().hour
        if hour < 12:
            greeting = "Good morning"
        elif hour < 18:
            greeting = "Good afternoon"
        else:
            greeting = "Good evening"
        print(f"\n{greeting}! Welcome to the Yoga & Meditation Guide Bot!")
        print("=" * 60)
        self.user_name = input("What's your name? ").strip()
        if self.user_name:
            print(f"\nNamaste, {self.user_name}! I'm here to guide you on your wellness journey.")
        else:
            self.user_name = "Friend"
            print(f"\nNamaste! I'm here to guide you on your wellness journey.")
    
    def show_menu(self):
        """Display main menu options"""
        print("\n" + "=" * 60)
        print("What would you like to explore today?")
        print("=" * 60)
        print("1. Yoga Poses")
        print("2. Meditation Techniques")
        print("3. Wellness Tips")
        print("4. Daily Practice Routine")
        print("5. Breathing Exercise")
        print("6. Exit")
        print("=" * 60)
    
    def yoga_poses_menu(self):
        """Handle yoga poses selection"""
        print("\nYOGA POSES")
        print("-" * 60)
        print("Select your experience level:")
        print("1. Beginner")
        print("2. Intermediate")
        print("3. Advanced")
        print("4. Back to main menu")

        choice = input("\nYour choice (1-4): ").strip()
        
        if choice == "1":
            self.show_poses("beginner")
        elif choice == "2":
            self.show_poses("intermediate")
        elif choice == "3":
            self.show_poses("advanced")
        elif choice == "4":
            return
        else:
            print("Invalid choice. Please try again.")
            self.yoga_poses_menu()
    
    def show_poses(self, level):
        """Display yoga poses for selected level"""
        poses = self.yoga_poses[level]
        print(f"\n{level.upper()} YOGA POSES")
        print("-" * 60)
        
        for i, pose in enumerate(poses, 1):
            print(f"\n{i}. {pose['name']}")
            print(f"   Benefits: {pose['benefits']}")
            print(f"   Duration: {pose['duration']}")
        
    print("\nTip: Always listen to your body and never push beyond your limits!")
    input("\nPress Enter to continue...")
    
    def meditation_menu(self):
        """Handle meditation techniques selection"""
        print("\nMEDITATION TECHNIQUES")
        print("-" * 60)
        print("Choose a meditation technique:")
        print("1. Breathing Meditation")
        print("2. Body Scan Meditation")
        print("3. Mindfulness Meditation")
        print("4. Loving-Kindness Meditation")
        print("5. Back to main menu")

        choice = input("\nYour choice (1-5): ").strip()
        
        techniques = ["breathing", "body_scan", "mindfulness", "loving_kindness"]
        
        if choice in ["1", "2", "3", "4"]:
            technique_key = techniques[int(choice) - 1]
            self.show_meditation(technique_key)
        elif choice == "5":
            return
        else:
            print("Invalid choice. Please try again.")
            self.meditation_menu()
    
    def show_meditation(self, technique_key):
        """Display meditation technique details"""
        technique = self.meditation_techniques[technique_key]
        print(f"\n{technique['name']}")
        print("-" * 60)
        print(f"Description: {technique['description']}")
        print(f"Recommended Duration: {technique['duration']}")
        print("\nSteps:")
        for i, step in enumerate(technique['steps'], 1):
            print(f"  {i}. {step}")
        
        print("\nTip: Consistency is more important than duration. Start small!")
        input("\nPress Enter to continue...")
    
    def show_wellness_tip(self):
        """Display a random wellness tip"""
        tip = random.choice(self.wellness_tips)
        print("\nWELLNESS TIP OF THE MOMENT")
        print("-" * 60)
        print(f"{tip}")
        print("-" * 60)
        input("\nPress Enter to continue...")
    
    def daily_routine(self):
        """Suggest a daily practice routine"""
        print("\nSUGGESTED DAILY ROUTINE")
        print("-" * 60)
        print("\nMorning Routine (15-20 minutes):")
        print("  1. 5 minutes: Breathing exercises")
        print("  2. 10 minutes: 3-4 beginner yoga poses")
        print("  3. 5 minutes: Mindfulness meditation")

        print("\nMidday Break (5-10 minutes):")
        print("  1. Stretch and move your body")
        print("  2. Practice deep breathing")
        print("  3. Take a short walk if possible")

        print("\nEvening Routine (15-20 minutes):")
        print("  1. 10 minutes: Gentle yoga poses")
        print("  2. 10 minutes: Body scan or loving-kindness meditation")
        print("  3. Reflect on your day with gratitude")

        print("\nRemember: Consistency is key! Even 5 minutes daily is beneficial.")
        print("-" * 60)
        input("\nPress Enter to continue...")
    
    def breathing_exercise(self):
        """Guide user through a breathing exercise"""
        print("\nGUIDED BREATHING EXERCISE")
        print("-" * 60)
        print("Let's practice the 4-7-8 breathing technique for relaxation.")
        print("\nThis exercise will help you:")
        print("  - Reduce anxiety and stress")
        print("  - Improve focus and calmness")
        print("  - Prepare for meditation or sleep")

        ready = input("\nAre you ready to begin? (yes/no): ").strip().lower()

        if ready in ["yes", "y"]:
            print("\nGet comfortable and let's begin...")
            print("-" * 60)

            for i in range(4):
                print(f"\n Round {i+1}/4:")
                input("  Press Enter to start...")
                print("  Breathe IN through your nose for 4 seconds... (1...2...3...4)")
                input("  Press Enter to continue...")
                print("  HOLD your breath for 7 seconds... (1...2...3...4...5...6...7)")
                input("  Press Enter to continue...")
                print("  Breathe OUT through your mouth for 8 seconds... (1...2...3...4...5...6...7...8)")

            print("\nExcellent! You've completed the breathing exercise!")
            print("Notice how you feel - more relaxed and centered.")
        else:
            print("\nNo problem! Come back when you're ready.")

        print("-" * 60)
        input("\nPress Enter to continue...")
    
    def run(self):
        """Main bot loop"""
        self.greet()
        
        while True:
            self.show_menu()
            choice = input(f"\n{self.user_name}, enter your choice (1-6): ").strip()
            
            if choice == "1":
                self.yoga_poses_menu()
            elif choice == "2":
                self.meditation_menu()
            elif choice == "3":
                self.show_wellness_tip()
            elif choice == "4":
                self.daily_routine()
            elif choice == "5":
                self.breathing_exercise()
            elif choice == "6":
                print(f"\nThank you for practicing with me, {self.user_name}!")
                print("Remember: Wellness is a journey, not a destination.")
                print("Namaste!\n")
                break
            else:
                print("\nInvalid choice. Please enter a number between 1 and 6.")


def main():
    """Main function to run the chatbot"""
    bot = YogaMeditationBot()
    bot.run()


if __name__ == "__main__":
    main()
