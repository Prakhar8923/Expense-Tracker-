# ============================================================
# Personal Expense Tracker - Main Application
# ============================================================
# This is the main file that runs our web application.
# We are using Flask, which is a simple Python web framework.
# Data is stored in a JSON file (no database needed).
# ============================================================

from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import json
import os
from datetime import datetime, date
from helpers import (
    load_expenses,
    save_expenses,
    generate_id,
    get_monthly_summary,
    get_category_summary,
    get_daily_totals,
    export_to_csv
)

# Create the Flask application
app = Flask(__name__)
app.secret_key = 'expense-tracker-bca-2026'  # Required for flash messages

# Path to our JSON data file
DATA_FILE = os.path.join(os.path.dirname(__file__), 'data', 'expenses.json')

# Expense categories available in the app
CATEGORIES = [
    'Food & Dining',
    'Transportation',
    'Shopping',
    'Entertainment',
    'Bills & Utilities',
    'Education',
    'Health',
    'Groceries',
    'Recharge & Subscriptions',
    'Others'
]


# ----------------------------------------------------------
# ROUTE: Home / Dashboard
# This is the main page that shows summary and recent expenses
# ----------------------------------------------------------
@app.route('/')
def dashboard():
    expenses = load_expenses(DATA_FILE)

    # Get current month and year
    today = date.today()
    current_month = today.strftime('%B %Y')  # e.g., "December 2026"

    # Calculate totals for dashboard
    monthly_summary = get_monthly_summary(expenses, today.year, today.month)
    category_summary = get_category_summary(expenses, today.year, today.month)

    # Get last 5 expenses for quick view
    recent_expenses = sorted(expenses, key=lambda x: x['date'], reverse=True)[:5]

    # Total of all time
    total_all_time = sum(exp['amount'] for exp in expenses)

    return render_template(
        'index.html',
        current_month=current_month,
        monthly_total=monthly_summary['total'],
        category_summary=category_summary,
        recent_expenses=recent_expenses,
        total_all_time=total_all_time,
        expense_count=len(expenses)
    )


# ----------------------------------------------------------
# ROUTE: Add Expense
# Shows form to add a new expense and handles form submission
# ----------------------------------------------------------
@app.route('/add', methods=['GET', 'POST'])
def add_expense():
    if request.method == 'POST':
        # Get data from the form
        title = request.form.get('title', '').strip()
        amount = request.form.get('amount', '').strip()
        category = request.form.get('category', '').strip()
        expense_date = request.form.get('date', '').strip()
        note = request.form.get('note', '').strip()

        # Simple validation
        if not title or not amount or not category or not expense_date:
            flash('Please fill in all required fields!', 'error')
            return render_template('add.html', categories=CATEGORIES)

        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError
        except ValueError:
            flash('Please enter a valid positive amount!', 'error')
            return render_template('add.html', categories=CATEGORIES)

        # Create expense entry
        expense = {
            'id': generate_id(),
            'title': title,
            'amount': amount,
            'category': category,
            'date': expense_date,
            'note': note,
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }

        # Load existing expenses, add new one, and save
        expenses = load_expenses(DATA_FILE)
        expenses.append(expense)
        save_expenses(DATA_FILE, expenses)

        flash(f'Expense "{title}" of ₹{amount:.2f} added successfully!', 'success')
        return redirect(url_for('dashboard'))

    return render_template('add.html', categories=CATEGORIES)


# ----------------------------------------------------------
# ROUTE: Expense History
# Shows all expenses with filtering options
# ----------------------------------------------------------
@app.route('/history')
def history():
    expenses = load_expenses(DATA_FILE)

    # Get filter parameters from URL
    filter_category = request.args.get('category', 'all')
    filter_month = request.args.get('month', 'all')
    sort_by = request.args.get('sort', 'date_desc')

    # Apply category filter
    if filter_category != 'all':
        expenses = [e for e in expenses if e['category'] == filter_category]

    # Apply month filter
    if filter_month != 'all':
        expenses = [e for e in expenses if e['date'].startswith(filter_month)]

    # Apply sorting
    if sort_by == 'date_desc':
        expenses.sort(key=lambda x: x['date'], reverse=True)
    elif sort_by == 'date_asc':
        expenses.sort(key=lambda x: x['date'])
    elif sort_by == 'amount_desc':
        expenses.sort(key=lambda x: x['amount'], reverse=True)
    elif sort_by == 'amount_asc':
        expenses.sort(key=lambda x: x['amount'])

    # Get unique months for filter dropdown
    all_expenses = load_expenses(DATA_FILE)
    months = sorted(set(e['date'][:7] for e in all_expenses), reverse=True)

    # Total of filtered expenses
    filtered_total = sum(e['amount'] for e in expenses)

    return render_template(
        'history.html',
        expenses=expenses,
        categories=CATEGORIES,
        months=months,
        filter_category=filter_category,
        filter_month=filter_month,
        sort_by=sort_by,
        filtered_total=filtered_total
    )


# ----------------------------------------------------------
# ROUTE: Delete Expense
# Deletes an expense by its ID
# ----------------------------------------------------------
@app.route('/delete/<expense_id>')
def delete_expense(expense_id):
    expenses = load_expenses(DATA_FILE)

    # Find and remove the expense
    expenses = [e for e in expenses if e['id'] != expense_id]
    save_expenses(DATA_FILE, expenses)

    flash('Expense deleted successfully!', 'success')
    return redirect(url_for('history'))


# ----------------------------------------------------------
# ROUTE: Reports
# Shows charts and analysis of spending
# ----------------------------------------------------------
@app.route('/reports')
def reports():
    expenses = load_expenses(DATA_FILE)
    today = date.today()

    # Data for charts
    category_summary = get_category_summary(expenses, today.year, today.month)
    daily_totals = get_daily_totals(expenses, today.year, today.month)

    # Monthly totals for the last 6 months
    monthly_data = []
    for i in range(5, -1, -1):
        month = today.month - i
        year = today.year
        if month <= 0:
            month += 12
            year -= 1
        summary = get_monthly_summary(expenses, year, month)
        month_name = date(year, month, 1).strftime('%b %Y')
        monthly_data.append({'month': month_name, 'total': summary['total']})

    # Highest single expense this month
    month_expenses = [e for e in expenses
                      if e['date'].startswith(today.strftime('%Y-%m'))]
    highest = max(month_expenses, key=lambda x: x['amount']) if month_expenses else None

    return render_template(
        'reports.html',
        category_summary=category_summary,
        daily_totals=daily_totals,
        monthly_data=monthly_data,
        highest_expense=highest
    )


# ----------------------------------------------------------
# ROUTE: Export to CSV
# Downloads expenses as a CSV file
# ----------------------------------------------------------
@app.route('/export')
def export():
    expenses = load_expenses(DATA_FILE)
    csv_path = export_to_csv(expenses)
    flash(f'Expenses exported to {csv_path}', 'success')
    return redirect(url_for('history'))


# ----------------------------------------------------------
# API ROUTE: Get chart data as JSON
# Used by JavaScript to draw charts
# ----------------------------------------------------------
@app.route('/api/chart-data')
def chart_data():
    expenses = load_expenses(DATA_FILE)
    today = date.today()

    category_summary = get_category_summary(expenses, today.year, today.month)
    daily_totals = get_daily_totals(expenses, today.year, today.month)

    # Monthly totals for the last 6 months
    monthly_data = []
    for i in range(5, -1, -1):
        month = today.month - i
        year = today.year
        if month <= 0:
            month += 12
            year -= 1
        summary = get_monthly_summary(expenses, year, month)
        month_name = date(year, month, 1).strftime('%b %Y')
        monthly_data.append({'month': month_name, 'total': summary['total']})

    return jsonify({
        'categories': category_summary,
        'daily': daily_totals,
        'monthly': monthly_data
    })


# ----------------------------------------------------------
# Run the application
# ----------------------------------------------------------
if __name__ == '__main__':
    # Create data directory if it doesn't exist
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)

    # Create empty expenses file if it doesn't exist
    if not os.path.exists(DATA_FILE):
        save_expenses(DATA_FILE, [])

    print('=' * 50)
    print('  Personal Expense Tracker')
    print('  Open http://127.0.0.1:5000 in your browser')
    print('=' * 50)
    app.run(debug=True)
