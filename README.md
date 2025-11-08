# Excel Data Cleaner & Summary Tool

A lightweight Python script that cleans Excel spreadsheets to prepare them for reporting, automation, or integration.  
It standardizes column names, trims text, removes duplicates, and generates a summary report.

## Features

- 🧾 Standardizes column names (lowercase, underscores, trimmed)
- ✂️ Removes extra spaces from text fields
- 🚫 Deletes exact duplicate rows
- 📊 Exports a cleaned Excel file and generates a text summary
- ⚙️ Ideal for preparing data for Power BI, ERP, or CRM systems

## Tech Stack

- Python 3
- [pandas](https://pandas.pydata.org/)
- [openpyxl](https://openpyxl.readthedocs.io/) (used by pandas to handle Excel files)

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/<your-username>/excel-data-cleaner.git
   cd excel-data-cleaner
