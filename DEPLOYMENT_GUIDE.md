================================================================================
STREAMLIT DASHBOARD - INSTALLATION & DEPLOYMENT GUIDE
================================================================================

🎯 QUICK START (5 MINUTES)
================================================================================

1. INSTALL REQUIREMENTS
   ─────────────────────────────────────────────────────────────────────────
   pip install streamlit pandas yfinance plotly requests


2. RUN LOCALLY
   ─────────────────────────────────────────────────────────────────────────
   streamlit run streamlit_dashboard.py

   Your browser will open at: http://localhost:8501


3. DEPLOY FREE (FOREVER)
   ─────────────────────────────────────────────────────────────────────────
   a) Push the file to GitHub:
      - Create a GitHub repo: https://github.com/new
      - Upload streamlit_dashboard.py
      - Also upload requirements.txt

   b) Deploy on Streamlit Cloud:
      - Go to https://share.streamlit.io
      - Click "New app"
      - Select your GitHub repo
      - Select branch: main
      - Select file: streamlit_dashboard.py
      - Click "Deploy"
      - App is LIVE! Share the URL with anyone.

   c) Your app is public at: https://share.streamlit.io/YOUR_USERNAME/REPO_NAME


================================================================================
SYSTEM REQUIREMENTS
================================================================================

📦 Python Version: 3.8 or higher
💾 RAM: 512 MB minimum (1 GB recommended)
🌐 Internet: Required (for real-time data fetching)
🔄 Updates: Data cached for 1 hour (reduces API calls)


================================================================================
INSTALLATION STEPS (DETAILED)
================================================================================

Option A: Windows Users
─────────────────────────────────────────────────────────────────────────────

1. Open Command Prompt (Win + R, type "cmd", press Enter)

2. Create project folder:
   mkdir mutual_funds_dashboard
   cd mutual_funds_dashboard

3. Create virtual environment (recommended):
   python -m venv venv
   venv\Scripts\activate

4. Install packages:
   pip install streamlit pandas yfinance plotly requests

5. Create requirements.txt (optional but recommended):
   streamlit
   pandas
   yfinance
   plotly
   requests

6. Run the app:
   streamlit run streamlit_dashboard.py

7. Dashboard opens automatically in your browser
   If not, go to: http://localhost:8501


Option B: Mac/Linux Users
─────────────────────────────────────────────────────────────────────────────

1. Open Terminal

2. Create project folder:
   mkdir mutual_funds_dashboard
   cd mutual_funds_dashboard

3. Create virtual environment:
   python3 -m venv venv
   source venv/bin/activate

4. Install packages:
   pip install streamlit pandas yfinance plotly requests

5. Run the app:
   streamlit run streamlit_dashboard.py


Option C: Google Colab (NO INSTALLATION)
─────────────────────────────────────────────────────────────────────────────

1. Open: https://colab.research.google.com

2. Create new notebook

3. In first cell, run:
   !pip install streamlit-option-menu &
   !streamlit run /dev/null 2>&1 &
   # Note: Colab support is limited; recommend local/cloud deployment


================================================================================
HOW TO USE THE DASHBOARD
================================================================================

📊 MAIN FEATURES
─────────────────────────────────────────────────────────────────────────────

1. SIDEBAR CONTROLS
   ✓ Analysis Period: Choose 1/2/3 years or all available data
   ✓ Select Funds: Pick which funds to display
   ✓ Show Sensex: Toggle benchmark on/off
   ✓ Chart Type: Normalized | Absolute NAV | Returns %
   ✓ Refresh Button: Clear cache & fetch fresh data


2. 📈 CHART TAB
   ✓ Interactive Plotly chart with zoom/pan
   ✓ Colored lines for each fund (color = fund house)
   ✓ Black dashed line = BSE Sensex
   ✓ ⭐ = Fund at all-time high
   ✓ Hover to see exact values
   ✓ Toggle funds on/off by clicking legend


3. 📊 PERFORMANCE TABLE TAB
   ✓ Sortable table with all metrics
   ✓ Color-coded CAGR: Green (>15%), Yellow (5-15%), Pink (<5%)
   ✓ Download as CSV
   ✓ Columns: Fund, Start Date, Start NAV, End NAV, NAV Change, 
     Total Return %, CAGR %, ATH, % from ATH, At ATH


4. 🏆 RANKINGS TAB
   ✓ Top 10 by CAGR
   ✓ Top 10 by Total Return
   ✓ All-Time High funds list
   ✓ Color-coded green/red for positive/negative


5. 📋 DETAILS TAB
   ✓ Deep dive on individual fund
   ✓ Key metrics: Start/End NAV, CAGR, ATH distance
   ✓ Individual fund vs Sensex comparison chart
   ✓ Full growth history


================================================================================
DEPLOYMENT OPTIONS
================================================================================

🌐 OPTION 1: STREAMLIT CLOUD (RECOMMENDED - FREE)
─────────────────────────────────────────────────────────────────────────────

✓ Free tier: 1 private app + unlimited public apps
✓ Uptime: 24/7 (auto sleep after 7 days of inactivity)
✓ No credit card required
✓ Auto-updates from GitHub

Steps:
1. Create GitHub repo with your files
2. Go to https://share.streamlit.io
3. Sign in with GitHub
4. Click "New app"
5. Select repo → branch → file
6. Click "Deploy"
7. Share the public URL

Cost: FREE (up to 3GB monthly usage)


🌐 OPTION 2: HEROKU (PAID)
─────────────────────────────────────────────────────────────────────────────

✓ More control
✓ Procfile configuration
✓ Custom domain

Cost: Starts at $5/month
Setup: More complex (needs Procfile, dyno)


🌐 OPTION 3: AWS/AZURE (ENTERPRISE)
─────────────────────────────────────────────────────────────────────────────

✓ Maximum flexibility
✓ Production-grade
✓ Custom domain
✓ Full control

Cost: $10-50+/month depending on traffic


================================================================================
CUSTOMIZATION
================================================================================

🎨 CHANGE COLORS

Edit FUND_COLORS dictionary in the script:

FUND_COLORS = {
    'Axis': '#FF6B6B',      # Red
    'HDFC': '#FFA07A',      # Orange
    'SBI': '#52C98A',       # Green
    # Add more fund houses...
}


📈 ADD MORE FUNDS

1. Get scheme code from: https://www.mfapi.in
2. Add to SCHEME_CODES:

SCHEME_CODES = {
    "New Fund Name": 123456,
    ...
}


🎯 CHANGE ANALYSIS PERIOD

Edit period_days dictionary:

period_days = {
    "2 Years": 730,
    "5 Years": 1825,    # New option
    ...
}


================================================================================
TROUBLESHOOTING
================================================================================

❌ "ModuleNotFoundError: No module named 'streamlit'"
   → Solution: pip install streamlit

❌ "API request timeout"
   → Solution: Check internet connection, data will be cached after 1st fetch

❌ "Some funds failed to load"
   → Solution: This is normal - some APIs are down
   → Refresh data using the sidebar button
   → Check fund scheme codes at: https://www.mfapi.in

❌ "Port 8501 already in use"
   → Solution: streamlit run app.py --logger.level=debug --server.port 8502

❌ "Data looks stale"
   → Solution: Click "Refresh All Data" button in sidebar to clear cache

❌ "Dashboard is slow"
   → Solution: Select fewer funds in sidebar
   → Data is cached for 1 hour, 2nd visit is instant


================================================================================
FILE STRUCTURE FOR GITHUB DEPLOYMENT
================================================================================

your-repo/
├── streamlit_dashboard.py      # Main app file
├── requirements.txt            # Dependencies
└── README.md                   # Description (optional)


requirements.txt contents:
───────────────────────────
streamlit==1.28.1
pandas==2.1.0
yfinance==0.2.32
plotly==5.17.0
requests==2.31.0


README.md example:
───────────────────────────
# Indian Mutual Funds Dashboard

Compare 21 Indian equity mutual funds vs BSE Sensex in real-time.

## Features
- Interactive charts with Plotly
- Performance rankings
- All-time high indicators
- Real-time data fetching

## How to use
```bash
pip install -r requirements.txt
streamlit run streamlit_dashboard.py
```


================================================================================
PERFORMANCE TIPS
================================================================================

1. DATA CACHING (Already implemented)
   - Data cached for 1 hour
   - Subsequent loads instant
   - Click "Refresh" to force new fetch

2. SELECT FEWER FUNDS
   - Showing all 21 funds is slower
   - Start with 5-10 funds
   - Add more as needed

3. USE SMALLER DATE RANGES
   - 1 year faster than 3 years
   - Change in sidebar

4. BROWSER OPTIMIZATION
   - Use latest Chrome/Firefox
   - Clear browser cache if slow


================================================================================
SUPPORT & RESOURCES
================================================================================

📚 Streamlit Docs: https://docs.streamlit.io
📚 Plotly Docs: https://plotly.com/python/
📊 AMFI API: https://www.mfapi.in

GitHub Issues: Create an issue if you find bugs
Community: https://discuss.streamlit.io


================================================================================
EXAMPLE URLS AFTER DEPLOYMENT
================================================================================

Local: http://localhost:8501
Streamlit Cloud: https://share.streamlit.io/YOUR_USERNAME/mutual-funds-dashboard/main/streamlit_dashboard.py
Heroku: https://your-app-name.herokuapp.com
Custom: https://funds.yourdomain.com


================================================================================
KEYBOARD SHORTCUTS (IN STREAMLIT)
================================================================================

R = Rerun
C = Clear cache
S = Settings


================================================================================
NEXT STEPS
================================================================================

1. ✅ Install Streamlit & dependencies
2. ✅ Run locally & test the dashboard
3. ✅ Create GitHub repo
4. ✅ Deploy to Streamlit Cloud (FREE)
5. ✅ Share URL with friends/family
6. ✅ Customize colors/funds as needed
7. ✅ (Optional) Add more features:
       - Email alerts for crosses
       - Watchlist saved to browser
       - Compare custom date ranges
       - Export PDF reports


================================================================================
QUESTIONS?
================================================================================

Streamlit: https://discuss.streamlit.io
Mutual Funds India: https://www.mfapi.in
AMFI: https://www.amfiindia.com
