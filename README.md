2026 Financial OS (Cash Flow Router)

A zero-dependency, single-file personal finance dashboard designed for the "Cash Flow Routing" method.

Unlike traditional budgeting apps that just track what you spent, the Financial OS acts as a router for your paycheck—telling you exactly how much to move to savings, how much to load onto your spending card, and how to automate your sinking funds before the month even begins.

🚀 Key Features

💸 The Cash Flow Router: A visual interface that takes your Checking Deposit and splits it into "Holding Tank" (Bills/Savings) and "Spending Card" (Living Expenses).

📉 Auto-Calculating Sinking Funds: Enter a target date and amount (e.g., Car Insurance due in March), and the app automatically calculates exactly how much to save per paycheck to hit that goal.

🏥 HSA & Medical Tracking: Dedicated bucket for tracking medical expenses paid via Health Savings Accounts, keeping them separate from your daily cash flow.

📊 Net Worth Dashboard: Track assets (401k, Roth IRA, Savings) vs. liabilities (Loans, Credit Cards) to see your real financial progress.

🗓️ Smart Pay Cycles: Anchored to a bi-weekly schedule, the app detects your current pay period and filters bills that are specifically due in that 14-day window.

🔒 100% Private: No database, no API keys, no servers. All data is stored in your browser's localStorage. You own your data.

🛠️ How It Works

This application is built as a Single File Web App. It contains the HTML, CSS (Tailwind), and JavaScript (React) all in one file.

"The Router" Philosophy

Input: You enter your paycheck amount on the Dashboard.

The Split: The app calculates:

Fixed Bills: Utilities and subscriptions due this cycle.

Sinking Funds: The exact portion needed for future yearly bills.

Living Expenses: Your allowance for food/gas.

The Output: It gives you two numbers:

Transfer to Savings: Money to hide away for bills/yearly expenses.

Transfer to Card: Your "Safe-to-Spend" money for the next 2 weeks.

📦 Installation & Usage

There is no installation required (no npm install, no node_modules).

Download the budget_app_v15.html file from this repository.

Open the file in any modern web browser (Chrome, Edge, Safari, Firefox).

That's it! The app runs entirely offline.

Initial Setup

Click the Edit Buckets tab.

Global Settings: Set your "Invisible Savings" (auto-deducted savings) and your "Fun Money Cap".

Add Your Bills:

Monthly Bills: Set the "Due Day" (1-31). The app will only charge you for these if the date falls in your current pay period.

Yearly Sinking Funds: Enter the total bill amount and the due date. The app does the math.

HSA/Medical: Log appointments to keep track of deductible spending.

💾 Data Persistence

This app uses your browser's Local Storage.

If you close the tab and reopen it, your data will still be there.

Note: If you clear your browser cache/cookies, your data will be erased.

Backup: To backup your data, you can simply save the HTML file (though currently, data export is a planned future feature).

🤝 Contributing

This is a personal project adapted for public use. Feel free to fork the repo and modify the React code within the <script> tags to add your own features!

Fork the Project

Create your Feature Branch

Commit your Changes

Push to the Branch

Open a Pull Request

📝 License

Distributed under the MIT License. See LICENSE for more information.

Built for the 2026 Fiscal Year.
