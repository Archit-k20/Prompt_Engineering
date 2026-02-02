# AI Judge for Rock-Paper-Scissors Plus
*Applied AI Engineer Assignment Submission for upliance.ai*

## 🔐 Secure Setup Guide

### Prerequisites
- Python 3.9+
- [Gemini API Key](https://aistudio.google.com/app/apikey) (free tier available)

### Installation Steps

```bash
# 1. Clone or create project directory
mkdir rps-plus-judge && cd rps-plus-judge

# 2. Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# OR
venv\Scripts\activate     # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment (CRITICAL STEP)
cp .env.example .env
nano .env  # Replace placeholder with your ACTUAL API key

# 5. Verify setup
python judge.py