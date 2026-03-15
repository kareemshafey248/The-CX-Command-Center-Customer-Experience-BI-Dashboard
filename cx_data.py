import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Create reproducible "random" data that feels 100% real
np.random.seed(42)

def generate_call_volume_data(days=30):
    """
    Generates realistic 30-day hourly call volume data.
    Simulates peak times (10am-2pm), lower volume on weekends,
    and calculates abandonment rates based on wait times.
    """
    start_date = datetime.now() - timedelta(days=days)
    dates = [start_date + timedelta(hours=i) for i in range(days * 24)]
    
    data = []
    for dt in dates:
        # Business logic: Weekends have 50% less volume
        is_weekend = dt.weekday() >= 5
        base_volume = 15 if is_weekend else 30
        
        # Business logic: Peak hours 9 AM - 4 PM
        hour_multiplier = 1.0
        if 9 <= dt.hour <= 16:
            hour_multiplier = 2.5
        elif 0 <= dt.hour <= 6:
            hour_multiplier = 0.2  # Night shift
            
        # Simulate Incoming Calls (Poisson distribution for realism)
        incoming = np.random.poisson(base_volume * hour_multiplier)
        
        # Simulate Wait Time (Exponentially increases with volume)
        avg_wait_time = max(10, int((incoming ** 1.2) * (np.random.uniform(0.5, 1.5))))
        
        # Calculate Abandoned Calls (Customers hang up if wait is too long)
        # Assuming ~5% abandon base, scaling up massively if wait > 120 seconds
        abandon_rate = 0.05 + (max(0, avg_wait_time - 60) * 0.002)
        abandon_rate = min(abandon_rate, 0.40) # Cap at 40%
        
        abandoned = int(incoming * abandon_rate)
        answered = incoming - abandoned
        
        data.append({
            "Timestamp": dt,
            "Date": dt.date(),
            "Hour": f"{dt.hour:02d}:00",
            "Incoming Calls": incoming,
            "Calls Answered": answered,
            "Calls Abandoned": abandoned,
            "Wait Time (sec)": avg_wait_time
        })
        
    return pd.DataFrame(data)

def generate_agent_performance():
    """
    Generates a realistic table of call center agents, their handling times,
    CSAT scores, and how many sales conversions they make.
    """
    agents = [
        ("Sarah Jenkins", "Sales"), ("Michael Chen", "Tech Support"),
        ("David Rossi", "Billing"), ("Emily Blunt", "Sales"),
        ("Marcus Johnson", "Tech Support"), ("Priya Patel", "Billing"),
        ("John Doe", "Sales"), ("Jane Smith", "Tech Support"),
        ("Liam Neeson", "Billing"), ("Emma Watson", "Sales")
    ]
    
    data = []
    for name, dept in agents:
        # Realism: Sales has longer calls but generates revenue. 
        # Tech Support has longest calls. Billing is fast.
        if dept == "Sales":
            base_aht = np.random.normal(400, 50)
            sales_conversion = np.random.uniform(0.12, 0.25)
        elif dept == "Tech Support":
            base_aht = np.random.normal(550, 80)
            sales_conversion = np.random.uniform(0.01, 0.05)
        else: # Billing
            base_aht = np.random.normal(180, 30)
            sales_conversion = np.random.uniform(0.05, 0.10)
            
        calls_handled = int(np.random.normal(1500, 200))
        csat = round(np.random.uniform(3.5, 4.9), 1)
        
        # Calculate Revenue (Assume average sale is $150)
        successful_sales = int(calls_handled * sales_conversion)
        revenue = successful_sales * 150
        
        data.append({
            "Agent Name": name,
            "Department": dept,
            "Calls Handled": calls_handled,
            "AHT (sec)": int(base_aht),
            "CSAT": csat,
            "Sales Conversions": successful_sales,
            "Revenue Generated ($)": revenue
        })
        
    return pd.DataFrame(data)

def generate_churn_risk_data():
    """
    Generates customer profiles with recent ticket interactions,
    wait times, and sentiment to feed into the Churn Predictor API.
    """
    tiers = ["Basic", "Pro", "Enterprise"]
    data = []
    
    for i in range(1, 101): # 100 recent active customers
        tier = np.random.choice(tiers, p=[0.6, 0.3, 0.1])
        recent_tickets = np.random.randint(1, 6)
        
        # Realism: If they have many tickets, sentiment drops and wait time perceived is higher
        base_sentiment = max(1.0, 5.0 - (recent_tickets * 0.8) + np.random.uniform(-1, 1))
        sentiment = round(min(5.0, base_sentiment), 1)
        
        avg_wait = int(np.random.normal(120, 60))
        if sentiment < 2.5:
            avg_wait += 150 # Angry customers usually waited longer
            
        days_since_active = np.random.randint(1, 40)
        
        data.append({
            "Customer ID": f"CUST-{1000+i}",
            "Subscription Tier": tier,
            "Recent Tickets": recent_tickets,
            "Avg Sentiment (1-5)": sentiment,
            "Avg Wait Time (sec)": max(10, avg_wait),
            "Days Since Active": days_since_active
        })
        
    return pd.DataFrame(data)

# Pre-generate datasets for the app to consume quickly
df_calls = generate_call_volume_data()
df_agents = generate_agent_performance()
df_churn = generate_churn_risk_data()
