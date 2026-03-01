import google.generativeai as genai
import os
import csv
from datetime import datetime
from dotenv import load_dotenv

# ==========================================
# 1. AUTO-SETUP: .env FILE 
# ==========================================
ENV_FILE = ".env"
if not os.path.exists(ENV_FILE):
    # Agar .env nahi hai, toh automatically create kar do
    with open(ENV_FILE, "w") as f:
        f.write("GEMINI_API_KEY=your_api_key_here\n")
    print(f"⚠️ Notice: A new '{ENV_FILE}' file has been created in your folder.")
    print("👉 Please open the '.env' file, paste your actual Gemini API key, and run this script again.")
    exit() # Script ko yahin rok do taaki user pehle key daale

# Load the keys from .env
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY or API_KEY == "your_api_key_here":
    print("🚨 ERROR: API Key is missing! Please add your real key inside the '.env' file.")
    exit()

# ==========================================
# 2. CONFIGURATION & AI SETUP
# ==========================================
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-2.5-flash')
LOG_FILE = "firewall_logs.csv"

# ==========================================
# 3. AUTO-SETUP: .csv LOG FILE
# ==========================================
if not os.path.exists(LOG_FILE):
    # Agar CSV nahi hai, toh automatically headers ke sath bana do
    with open(LOG_FILE, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Timestamp", "Amount", "Reason", "AI_Decision", "Status"])
    print(f"✅ Auto-created '{LOG_FILE}' for tracking transactions.\n")

# ==========================================
# 4. CORE FUNCTIONS
# ==========================================
def log_transaction(amount, reason, decision, status):
    """Saves the transaction result to a local CSV file"""
    with open(LOG_FILE, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), amount, reason, decision, status])

def ai_scam_shield(amount, reason):
    """The AI Brain"""
    prompt = f"""
    You are a cybersecurity AI for an Indian Bank. 
    A user is trying to transfer ₹{amount}. The reason given is: "{reason}".
    Analyze if this reason sounds like psychological manipulation, an urgency scam, or fake official threat.
    Reply strictly with exactly one word: SAFE or SCAM.
    """
    try:
        response = model.generate_content(prompt)
        decision = response.text.strip().upper()
        
        if "SCAM" in decision:
            print("\n❌ [ACTION BLOCKED] Threat Detected! Transaction Parked.")
            log_transaction(amount, reason, decision, "BLOCKED")
            return False
        else:
            print("\n✅ [ACTION PASSED] Transaction looks natural. Proceeding to Settlement.")
            log_transaction(amount, reason, decision, "ALLOWED")
            return True
            
    except Exception as e:
        print(f"\n⚠️ API Error: {e}")
        return False

# ==========================================
# 5. THE INTERACTIVE CLI
# ==========================================
def run_project():
    print("="*50)
    print("🛡️ SENTINEL-CLEAR: AI PSYCHOLOGICAL FIREWALL 🛡️")
    print("="*50)
    print("Type 'exit' in amount to close the application.\n")

    while True:
        amount_input = input("\n💸 Enter Transfer Amount (₹): ")
        if amount_input.lower() == 'exit':
            print("Shutting down firewall... Goodbye!")
            break
            
        reason_input = input("📝 Enter Reason for Transfer: ")
        
        print("🔍 Scanning context via AI...")
        ai_scam_shield(amount_input, reason_input)

if __name__ == "__main__":
    run_project()