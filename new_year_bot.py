import tweepy
import time
from datetime import datetime
import pytz
import platform

# --- 1. CONFIGURATION ---
API_KEY = ""
API_SECRET = ""
ACCESS_TOKEN = ""
ACCESS_SECRET = ""

# --- 2. SETUP AUTHENTICATION ---
client = tweepy.Client(
    consumer_key=API_KEY,
    consumer_secret=API_SECRET,
    access_token=ACCESS_TOKEN,
    access_token_secret=ACCESS_SECRET
)

def test_authentication():
    try:
        user = client.get_me()
        print(f"✅ Authentication successful! Logged in as: @{user.data.username}")
        return True
    except Exception as e:
        print(f"❌ Authentication failed: {e}")
        return False

# --- 3. GET OS DETAILS ---
def get_os_info():
    system = platform.system()
    if system == "Linux":
        try:
            # Gets detailed distro info like "Ubuntu 22.04"
            info = platform.freedesktop_os_release()
            return f"{info.get('NAME', 'Linux')} {info.get('VERSION_ID', '')}"
        except:
            return "Linux"
    return system

# --- 4. TIME CALCULATION ---
saudi_tz = pytz.timezone('Asia/Riyadh')
# Set your desired target time here
target_date = saudi_tz.localize(datetime(2025, 12, 29, 11, 21, 0))

def wait_and_post():
    now = datetime.now(saudi_tz)
    remaining_seconds = (target_date - now).total_seconds()

    if remaining_seconds > 0:
        print(f"Current Time (Saudi): {now.strftime('%H:%M:%S')}")
        print(f"Waiting {remaining_seconds:.0f} seconds...")
        
        time.sleep(remaining_seconds)
        
        # --- 5. THE POST ---
        try:
            # Get info at the exact moment of posting
            post_time = datetime.now(saudi_tz).strftime('%Y-%m-%d %I:%M %p')
            os_info = get_os_info()
            
            message = f"Happy New Year 2026! 🇸🇦✨\n #SaudiArabia #Riyadh ##HappyNewYear2026 #HappyNewYear\nSent from: {os_info} \nTime: {post_time} (KSA)"
            
            client.create_tweet(text=message)
            print(f"Successfully posted to X at {post_time}!")
        except Exception as e:
            print(f"Failed to post: {e}")
    else:
        print("The target time has already passed!")

if __name__ == "__main__":
    if test_authentication():
        wait_and_post()