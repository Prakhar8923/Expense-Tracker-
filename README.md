# 💰 Personal Expense Tracker

A simple and clean **Personal Expense Tracker** web application built with **Python (Flask)**. This project helps you track your daily expenses, view spending history, filter expenses by category or month, and visualize your spending habits through interactive charts.

> **BCA Final Year Project — 2026**

---

## 📌 Features

- ✅ **Add Expenses** — Record your daily spending with title, amount, category, date, and optional notes
- ✅ **Dashboard** — Quick overview of monthly spending, category breakdown, and recent expenses
- ✅ **Expense History** — View all expenses with filtering (by category, month) and sorting options
- ✅ **Reports & Charts** — Interactive charts showing:
  - 🍩 Category-wise spending (Doughnut Chart)
  - 📅 Daily spending (Bar Chart)
  - 📈 Monthly trend (Line Chart)
- ✅ **Delete Expenses** — Remove any expense with one click
- ✅ **Export to CSV** — Download all expenses as a CSV file
- ✅ **No Database Required** — Data stored in a simple JSON file
- ✅ **Responsive Design** — Works on both desktop and mobile

---

## 🛠️ Technologies Used

| Technology | Purpose |
|-----------|---------|
| **Python 3** | Backend programming language |
| **Flask** | Lightweight web framework |
| **HTML5** | Page structure |
| **CSS3** | Styling and responsive design |
| **JavaScript** | Frontend interactivity |
| **Chart.js** | Interactive charts and graphs |
| **JSON** | Data storage (file-based, no database) |

---

## 📁 Project Structure

```
personal-expense-tracker/
│
├── app.py                  # Main Flask application (routes & logic)
├── helpers.py              # Helper functions (load, save, calculations)
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation (this file)
│
├── data/
│   └── expenses.json       # Expense data stored here (JSON format)
│
├── exports/                # CSV exports saved here (auto-created)
│
├── static/
│   ├── css/
│   │   └── style.css       # All styles for the application
│   └── js/
│       └── script.js       # JavaScript for interactivity
│
└── templates/
    ├── base.html            # Base template (navbar, footer, layout)
    ├── index.html           # Dashboard page
    ├── add.html             # Add expense form
    ├── history.html         # Expense history with filters
    └── reports.html         # Charts and reports page
```

---

## 🚀 How to Run

### Prerequisites
- Python 3.8 or higher installed on your system
- pip (Python package manager)

### Steps

1. **Clone or Download the project**
   ```bash
   git clone https://github.com/YOUR_USERNAME/personal-expense-tracker.git
   cd personal-expense-tracker
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open in browser**
   ```
   http://127.0.0.1:5000
   ```

---

## 📸 Screenshots

### Dashboard
> Shows monthly spending summary, category breakdown with progress bars, and recent expenses at a glance.

### Add Expense
> Simple form to record an expense with title, amount, category, date, and optional note.

### Expense History
> Filterable and sortable table of all expenses with delete option and CSV export.

### Reports
> Interactive charts — doughnut chart for categories, bar chart for daily spending, and line chart for monthly trend.

---

## 📝 How It Works

1. **Data Storage**: All expenses are stored in `data/expenses.json` file. No database setup is required.

2. **Adding an Expense**: When you fill the form and click "Save", the data is sent to the Flask server, which creates a new expense entry with a unique ID and saves it to the JSON file.

3. **Dashboard Calculations**: The helper functions in `helpers.py` read the JSON file and calculate totals for the current month, group expenses by category, and find recent expenses.

4. **Charts**: The reports page uses Chart.js (a JavaScript library) to draw interactive charts. The data is passed from Python to JavaScript through Jinja2 templates.

5. **Filtering & Sorting**: The history page uses URL query parameters to filter expenses by category or month, and sort them by date or amount.

6. **Export**: The export feature reads all expenses and writes them to a CSV file in the `exports/` folder.

---

## 🔧 Key Python Concepts Used

- **Flask Framework** — Routing, templates, form handling, flash messages
- **File Handling** — Reading and writing JSON files
- **List Comprehensions** — Filtering and transforming data
- **Dictionary Operations** — Grouping and summarizing expenses
- **Date & Time** — Working with dates for filtering and sorting
- **UUID** — Generating unique IDs for each expense
- **CSV Module** — Exporting data to CSV format

---

## 🎯 Future Improvements (Scope)

- Add user login/authentication
- Add budget setting and alerts
- Add edit expense functionality
- Use SQLite database for larger data
- Add dark mode toggle
- Monthly PDF report generation

---

## 👨‍🎓 Project By

**Name**: Prakhar  
**Course**: BCA (Bachelor of Computer Applications)  
**Year**: Final Year — 2026  
**Project**: Personal Expense Tracker

---

## 📄 License

This project is for educational purposes as part of a BCA final year project.
