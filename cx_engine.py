import pandas as pd
import numpy as np

def predict_churn_risk(customer_data: dict) -> dict:
    """
    Predicts Custom Churn Risk (0-100%).
    Takes in a dictionary representing a customer profile:
    {
        'Recent Tickets': int,
        'Avg Sentiment (1-5)': float,
        'Avg Wait Time (sec)': int,
        'Subscription Tier': str
    }
    """
    score = 0
    factors = {}
    
    # 1. Sentiment impact (Heaviest weight)
    sentiment = customer_data.get('Avg Sentiment (1-5)', 3.0)
    if sentiment < 2.0:
        sent_risk = 40
    elif sentiment < 3.0:
        sent_risk = 25
    elif sentiment < 4.0:
        sent_risk = 10
    else:
        sent_risk = 0
    
    score += sent_risk
    factors["Poor Sentiment Risk"] = sent_risk
    
    # 2. Ticket Volume (Friction)
    tickets = customer_data.get('Recent Tickets', 1)
    if tickets >= 5:
        ticket_risk = 30
    elif tickets >= 3:
        ticket_risk = 15
    elif tickets == 2:
        ticket_risk = 5
    else:
        ticket_risk = 0
        
    score += ticket_risk
    factors["High Ticket Volume Risk"] = ticket_risk
    
    # 3. Wait Time Tolerance
    wait_time = customer_data.get('Avg Wait Time (sec)', 60)
    tier = customer_data.get('Subscription Tier', 'Basic')
    
    # Enterprise customers have less tolerance for waiting
    tolerance_threshold = 60 if tier == 'Enterprise' else 180
    
    wait_risk = 0
    if wait_time > tolerance_threshold * 2:
        wait_risk = 30
    elif wait_time > tolerance_threshold:
        wait_risk = 15
        
    score += wait_risk
    factors["Excessive Wait Risk"] = wait_risk

    # Final logic boundaries
    risk_score = min(score, 100)
    
    if risk_score >= 75:
        category = "CRITICAL RISK"
        action = "Immediate Account Manager Intervention Required"
        color = "#EF4444"
    elif risk_score >= 40:
        category = "MODERATE RISK"
        action = "Send proactive 'We care' discount email"
        color = "#F5A623"
    else:
        category = "HEALTHY"
        action = "Monitor passively"
        color = "#10B981"
        
    return {
        "risk_score": risk_score,
        "category": category,
        "action_recommended": action,
        "color": color,
        "factors": factors
    }

def analyze_sales_conversion(df_agents: pd.DataFrame) -> dict:
    """
    Analyzes agent performance dataset and extracts top sales metrics.
    """
    total_sales = df_agents["Sales Conversions"].sum()
    total_revenue = df_agents["Revenue Generated ($)"].sum()
    
    # Best sales converter (Most Revenue)
    top_seller_idx = df_agents["Revenue Generated ($)"].idxmax()
    top_seller = df_agents.iloc[top_seller_idx]
    
    # Highest converting department
    dept_sales = df_agents.groupby("Department")["Sales Conversions"].sum().reset_index()
    top_dept_idx = dept_sales["Sales Conversions"].idxmax()
    top_dept = dept_sales.iloc[top_dept_idx]
    
    return {
        "total_conversions": int(total_sales),
        "total_revenue": float(total_revenue),
        "top_agent_name": top_seller["Agent Name"],
        "top_agent_revenue": float(top_seller["Revenue Generated ($)"]),
        "top_dept_name": top_dept["Department"],
        "top_dept_sales": int(top_dept["Sales Conversions"])
    }
