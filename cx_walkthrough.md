# 🏢 Portfolio Guide: The CX Command Center

This document explains your new Customer Experience (CX) Business Intelligence project so you can comfortably present it in a job interview.

## 1. The Data: Where it came from & what you need from a real manager

**Where did *this* data come from?**
For this portfolio project, I generated **synthetic (simulated) data** using Python. I built an algorithm that perfectly mimics real human behavior over a 30-day period (e.g., fewer calls on weekends, huge spikes at 10 AM, customers hanging up if wait time > 60s). It mathematically connects those behaviors to your agent stats and generates a realistic churn probability constraint.

**What data do you need from a real manager to build this at a new job?**
If you join a CS team, you need to ask the manager (or the IT team) for **CSV exports** or API access from their phone/ticketing software (like Zendesk, Salesforce, Talkdesk, or Intercom). 

You specifically need these 3 datasets:
1.  **Call Logs Tab (The "Phone System" Export):**
    *   *Columns needed:* Call Timestamp, Answered (Yes/No), Wait Time before answered/hung up.
2.  **Agent Performance Tab (The "Zendesk/Salesforce" Export):**
    *   *Columns needed:* Agent Name, Department, Total Tickets Solved, Average Handling Time (AHT) per ticket, Post-call CSAT Survey Score.
3.  **CRM / Sales Tab (The "Revenue" Export):**
    *   *Columns needed:* Agent Name, Number of Upgrades Sold, Revenue from Upgrades. (We join this with the Agent tab to prove CS makes money).

---

## 2. Explaining the 4 Navigation Pages to a Recruiter

When presenting this dashboard, here is how you explain what each page does and how it helps the company:

### Page 1: 📈 Executive Overview
*   **What it is:** The "CEO level" summary page. It tracks the 4 most important numbers: Total Volume, Abandonment Rate, Revenue, and CSAT, plus a 30-day visual trend.
*   **How it helps the company:** Directors don't have time to look at every agent. This page tells them in 5 seconds if the entire department is healthy or if things are breaking down compared to last month.

### Page 2: 📞 Call Center Operations Data
*   **What it is:** The "Manager's Bottleneck Finder". It maps out the average wait time for every hour of the day, and cross-references it with how many people abandon their call.
*   **How it helps the company:** It proves *exactly when* the company needs to hire more staff. If the chart shows wait times spiking to 90 seconds at 2:00 PM causing a 30% abandon rate, the manager knows to shift employee lunch breaks to fix the 2:00 PM gap.

### Page 3: 💰 Agent Revenue & Efficiency Leaderboard
*   **What it is:** A roster ranking the 10 support agents. It highlights who is fastest (AHT), who is friendliest (CSAT), and who sells the most (Revenue).
*   **How it helps the company:** It turns Customer Service from a "Cost Center" (a department that just spends money) into a "Profit Center" (a department that makes money). Managers use this page to know exactly who deserves a promotion, and who needs more training.

### Page 4: 🚨 AI Churn Prediction Engine
*   **What it is:** An AI algorithm that scans the customer database and scores them 0 to 100% on how likely they are to cancel their subscription today.
*   **How it helps the company:** Proactive retention. Instead of waiting for a high-value "Enterprise" customer to quit because they had 5 bad support tickets last week, the dashboard flags them in RED. An account manager can immediately call them with an apology or a discount, saving the company thousands of dollars.

---

## 3. How to build *any* project like this easily in the future

The secret to building these high-level analyst projects rapidly is trusting this 3-step architecture:

1.  **The Engine Room ([data.py](file:///c:/Users/Karim/.gemini/antigravity/scratch/goalkeeper-analysis/cx_command_center/cx_data.py) / [engine.py](file:///c:/Users/Karim/.gemini/antigravity/scratch/goalkeeper-analysis/cx_command_center/cx_engine.py)):**
    *   Never put all your logic in the app file. Build separate Python files to handle the math. If it involves pulling in a CSV, formatting dates, or running an AI condition (like `if sentiment < 2.0 and wait_time > 180: risk = High`), do it *behind the scenes*.
2.  **The UI Skeleton ([app.py](file:///c:/Users/Karim/.gemini/antigravity/scratch/goalkeeper-analysis/cx_command_center/app.py)):**
    *   Use Streamlit. Build the sidebar navigation first. Then, build the empty layout for each page using `st.columns()` and markdown `<div class="card">`. Make sure the typography (fonts, spacing, soft borders) is perfect before you put any numbers in.
3.  **Deploying the Charts:**
    *   Once the skeleton is there, use `plotly.express` to inject the charts into the empty columns. Plotly is the industry standard for Python dashboards because it is interactive by default.

By separating the "Math" from the "Visuals", you can build massive, complex data tools in a matter of hours.
