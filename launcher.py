"""
🌭 Not Hot Dogs - Ultimate Launcher
Choose your experience!
"""

import subprocess
import sys
import os

def clear_screen():
    """Clear the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    """Print the main banner."""
    banner = """
    🌭🌭🌭🌭🌭🌭🌭🌭🌭🌭🌭🌭🌭🌭🌭🌭🌭🌭🌭🌭
    🌭                                          🌭
    🌭         NOT HOT DOGS DETECTOR           🌭
    🌭            Created by Aditya Dhiman      🌭
    🌭                                          🌭
    🌭🌭🌭🌭🌭🌭🌭🌭🌭🌭🌭🌭🌭🌭🌭🌭🌭🌭🌭🌭
    
        "AI-powered hot dog detection that works!" - Aditya Dhiman
    """
    print(banner)

def print_menu():
    """Print the menu options."""
    print("\n🚀 Choose your hot dog detection experience:\n")
    
    options = [
        ("1", "📱 Live Camera", "Real-time webcam detection", "python live_detector.py"),
        ("2", "🎬 GitHub Demo", "Epic animated showcase", "python github_demo.py"),
        ("3", "📊 Batch Process", "Analyze all sample images", "python batch_processor.py sample_images"),
        ("4", "🥚 Easter Egg", "Aditya's special mode", "python github_demo.py --aditya"),
        ("q", "🚪 Quit", "Exit the launcher", "")
    ]
    
    for key, title, desc, cmd in options:
        print(f"  [{key}] {title}")
        print(f"      {desc}")
        if cmd:
            print(f"      Command: {cmd}")
        print()

def run_command(command):
    """Run a command and handle errors."""
    try:
        print(f"\n🚀 Running: {command}")
        print("=" * 50)
        
        if command.startswith("streamlit"):
            print("🌐 Starting web app...")
            print("📱 Open your browser to: http://localhost:8501")
            print("⏹️  Press Ctrl+C to stop the server")
        
        subprocess.run(command, shell=True, check=True)
        
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error running command: {e}")
        input("\nPress Enter to continue...")
    except KeyboardInterrupt:
        print(f"\n🛑 Command interrupted by user")
        input("\nPress Enter to continue...")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        input("\nPress Enter to continue...")

def check_requirements():
    """Check if required files exist."""
    required_files = [
        "hotdog_detector.py",
        "web_app.py", 
        "live_detector.py",
        "github_demo.py",
        "batch_processor.py"
    ]
    
    missing_files = [f for f in required_files if not os.path.exists(f)]
    
    if missing_files:
        print(f"⚠️  Warning: Missing files: {', '.join(missing_files)}")
        print("Some options may not work correctly.")
        input("Press Enter to continue anyway...")

def main():
    """Main launcher function."""
    try:
        while True:
            clear_screen()
            print_banner()
            check_requirements()
            print_menu()
            
            choice = input("👉 Enter your choice: ").strip().lower()
            
            commands = {
                "1": "python live_detector.py",
                "2": "python github_demo.py",
                "3": "python batch_processor.py sample_images",
                "4": "python github_demo.py --aditya"
            }
            
            if choice == "q":
                print("\n👋 Thanks for using Not Hot Dogs Detector!")
                print("Created with ❤️ by Aditya Dhiman")
                break
            elif choice in commands:
                run_command(commands[choice])
            else:
                print(f"\n❌ Invalid choice: {choice}")
                input("Press Enter to try again...")
    
    except KeyboardInterrupt:
        print(f"\n\n👋 Goodbye! See you later!")
    except Exception as e:
        print(f"\n❌ Launcher error: {e}")

if __name__ == "__main__":
    main()