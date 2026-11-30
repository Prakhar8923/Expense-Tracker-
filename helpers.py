# ============================================================
# Helper Functions for Personal Expense Tracker
# ============================================================
# This file contains utility functions used by app.py
# Functions here handle data loading, saving, and calculations
# ============================================================

import json
import os
import csv
import uuid
from datetime import datetime, date
import calendar


def generate_id():
    """
    Generate a unique ID for each expense.
    Uses Python's uuid library to create a short unique string.
    """
    return str(uuid.uuid4())[:8]


def load_expenses(filepath):
    """
    Load expenses from the JSON file.
    If the file doesn't exist or is empty, returns an empty list.
    
    Parameters:
        filepath (str): Path to the JSON file
    
    Returns:
        list: List of expense dictionaries
    """
    try:
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data if isinstance(data, list) else []
        return []
    except (json.JSONDecodeError, IOError):
        return []


def save_expenses(filepath, expenses):
    """
    Save expenses to the JSON file.
    Creates the directory if it doesn't exist.
    
    Parameters:
        filepath (str): Path to the JSON file
        expenses (list): List of expense dictionaries
    """
    # Create directory if it doesn't exist
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(expenses, f, indent=2, ensure_ascii=False)


def get_monthly_summary(expenses, year, month):
    """
    Calculate the total spending for a specific month.
    
    Parameters:
        expenses (list): All expenses
        year (int): Year to filter (e.g., 2026)
        month (int): Month to filter (1-12)
    
    Returns:
        dict: Dictionary with 'total' and 'count'
    """
    # Create month string like "2026-12"
    month_str = f"{year}-{month:02d}"
    
    # Filter expenses for this month
    month_expenses = [e for e in expenses if e['date'].startswith(month_str)]
    
    total = sum(e['amount'] for e in month_expenses)
    count = len(month_expenses)
    
    return {'total': round(total, 2), 'count': count}


def get_category_summary(expenses, year, month):
    """
    Calculate spending per category for a specific month.
    
    Parameters:
        expenses (list): All expenses
        year (int): Year to filter
        month (int): Month to filter
    
    Returns:
        dict: Dictionary with category names as keys and totals as values
    """
    month_str = f"{year}-{month:02d}"
    month_expenses = [e for e in expenses if e['date'].startswith(month_str)]
    
    summary = {}
    for expense in month_expenses:
        category = expense['category']
        if category in summary:
            summary[category] += expense['amount']
        else:
            summary[category] = expense['amount']
    
    # Round all values
    return {k: round(v, 2) for k, v in summary.items()}


def get_daily_totals(expenses, year, month):
    """
    Calculate daily spending totals for a specific month.
    Used to draw the daily spending chart.
    
    Parameters:
        expenses (list): All expenses
        year (int): Year to filter
        month (int): Month to filter
    
    Returns:
        list: List of dicts with 'day' and 'total' keys
    """
    month_str = f"{year}-{month:02d}"
    month_expenses = [e for e in expenses if e['date'].startswith(month_str)]
    
    # Get number of days in the month
    days_in_month = calendar.monthrange(year, month)[1]
    
    # Calculate total for each day
    daily = {}
    for expense in month_expenses:
        day = int(expense['date'].split('-')[2])
        if day in daily:
            daily[day] += expense['amount']
        else:
            daily[day] = expense['amount']
    
    # Create list with all days (0 for days with no expenses)
    result = []
    for day in range(1, days_in_month + 1):
        result.append({
            'day': day,
            'total': round(daily.get(day, 0), 2)
        })
    
    return result


def export_to_csv(expenses):
    """
    Export all expenses to a CSV file.
    The CSV file is saved in the 'exports' folder.
    
    Parameters:
        expenses (list): All expenses
    
    Returns:
        str: Path to the exported CSV file
    """
    # Create exports directory
    export_dir = os.path.join(os.path.dirname(__file__), 'exports')
    os.makedirs(export_dir, exist_ok=True)
    
    # Create filename with current date
    filename = f"expenses_{date.today().strftime('%Y%m%d')}.csv"
    filepath = os.path.join(export_dir, filename)
    
    # Write CSV file
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        
        # Write header row
        writer.writerow(['Date', 'Title', 'Category', 'Amount (₹)', 'Note'])
        
        # Sort by date and write each expense
        sorted_expenses = sorted(expenses, key=lambda x: x['date'], reverse=True)
        for exp in sorted_expenses:
            writer.writerow([
                exp['date'],
                exp['title'],
                exp['category'],
                exp['amount'],
                exp.get('note', '')
            ])
    
    return filepath
