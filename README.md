# 🛡️ Sentinel-Clear: AI Psychological Firewall

A highly reliable, AI-powered cybersecurity tool built with **Python**, **Google Gemini AI**, and **CSV Logging**.

This project provides an intelligent layer of security for financial transactions by analyzing the *context* and *reason* behind a transfer. Instead of just looking at standard fraud markers, it uses advanced LLMs to detect psychological manipulation, urgency scams, and fake official threats.

---

## 🏗 Architecture

The system is designed as a lightweight, interactive command-line interface (CLI) application with three main components:

1. **The Interactive CLI (Python):** Collects transaction details (amount and reason) directly from the user in a continuous loop.
2. **The AI Brain (Google Gemini 2.5 Flash):** Acts as the core analytical engine. It evaluates the user's intent to determine if the transaction context resembles known psychological scams.
3. **The Audit Log (CSV):** Automatically records all transaction attempts, their reasons, AI decisions (`SAFE` or `SCAM`), and the final status (`ALLOWED` or `BLOCKED`) for future auditing and analysis.

<br>

## 🚀 Quick Start (Local Setup)

Follow these simple steps to run the AI Firewall on your local machine.

### 1. Clone the Repository
```bash
git clone https://github.com/sahil8017/Psychological_Firewall_Project.git
cd Psychological_Firewall_Project
```

### 2. Create a Virtual Environment
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
You'll need the Google Generative AI SDK and `python-dotenv`.
```bash
pip install -r requirements.txt
```

### 4. Configure Your AI API Key
Run the application for the first time. It will automatically generate a `.env` file for you:
```bash
python firewall_app.py
```
Open the newly created `.env` file and replace the placeholder with your actual **Gemini API Key**:
```env
GEMINI_API_KEY=your_actual_api_key_here
```

### 5. Start the Firewall
Run the script again to start protecting transactions:
```bash
python firewall_app.py
```

<br>

## 💻 Usage Example

Once running, the CLI will prompt you for an amount and a reason:

```text
==================================================
🛡️ SENTINEL-CLEAR: AI PSYCHOLOGICAL FIREWALL 🛡️
==================================================
Type 'exit' in amount to close the application.

💸 Enter Transfer Amount (₹): 50000
📝 Enter Reason for Transfer: Police station fine for money laundering case immediately

🔍 Scanning context via AI...

❌ [ACTION BLOCKED] Threat Detected! Transaction Parked.
```

If the transaction is natural (e.g., "Paying rent for March"), the AI will allow it to pass to settlement.

<br>

## 🗄️ Checking the Audit Logs

All transactions, whether blocked or allowed, are automatically stored in `firewall_logs.csv` in the same directory.
You can open this file in Excel, Google Sheets, or view it via terminal:

```bash
# On Windows
type firewall_logs.csv

# On macOS/Linux
cat firewall_logs.csv
```

<br>

## 🛠 Tech Stack Details

- **Language:** Python 3.x
- **AI/LLM:** [Google Gemini API (gemini-2.5-flash)](https://ai.google.dev/) (For high-speed, accurate contextual analysis)
- **Environment Management:** `python-dotenv` (Secure API key handling)
- **Data Storage:** Standard Python `csv` module (Lightweight persistent storage)
