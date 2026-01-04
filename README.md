# 📊 Smart Excel Consolidator & Cleaner

### 🚀 Live Demo
**Coming  Soon**

### 📖 Overview
A Streamlit-based Web Application designed to automate the process of merging and cleaning sales reports from multiple branches. It handles messy data (different file formats, junk rows, inconsistent column names) and generates a standardized Master Report instantly.

### ⚠️ The Problem
Operations managers often receive data in various formats:
- **Branch A:** Sends CSV files.
- **Branch B:** Sends Excel files with "junk" header rows.
- **Branch C:** Uses different column names (e.g., 'Qty' instead of 'Units Sold').
  
Manually cleaning and merging these takes hours.

### ✅ The Solution
This tool automates the ETL (Extract, Transform, Load) process:
1. **Auto-Detects** file types (CSV vs Excel).
2. **Cleans Data** by removing specific junk rows based on logic.
3. **Normalizes** column names to a standard format.
4. **Aggregates** everything into a downloadable Master Excel file.

### 🛠️ Tech Stack
- **Python** (Core Logic)
- **Pandas** (Data Manipulation)
- **Streamlit** (User Interface)
- **XlsxWriter** (Excel Export Engine)

### 📸 Screenshots
*Comming Soon*

### ⚙️ How to Run Locally
1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/Smart-Excel-Consolidator.git](https://github.com/YOUR_USERNAME/Smart-Excel-Consolidator.git)