import streamlit as st
import pandas as pd
import io

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="Smart Excel Consolidator", page_icon="🧹", layout="centered")

# --- UI HEADER ---
st.title("🧹 Smart Excel Consolidator")
st.markdown("### The easiest way to merge & clean your corporate data.")

# --- THE "PROBLEM/SOLUTION" SECTION (Hidden in an expander) ---
with st.expander("ℹ️ How this tool saves you time (Click to read)"):
    st.write("""
    **Does this sound familiar?**
    * You have 10+ Excel files from different teams.
    * One team sends CSV, another sends Excel.
    * The columns never match (e.g., 'Qty' vs 'Units_Sold').
    
    **This tool solves it instantly:**
    1. **Upload** all your messy files below.
    2. **Click Run** to let our AI logic clean them.
    3. **Download** one perfect Master Sheet.
    """)

st.divider()

# --- 2. SAMPLE DATA DOWNLOAD (CRITICAL FOR PORTFOLIO) ---
st.subheader("1️⃣ Don't have files? Try with ours")
st.caption("Download these sample messy files to test the tool.")

# --- CREATE SAMPLE DATA ---

# 1. Mumbai (CSV, Clean)
sample_data_mumbai = pd.DataFrame({
    'Date': ['2024-01-01', '2024-01-02'], 
    'Product': ['Laptop', 'Mouse'], 
    'Units_Sold': [5, 12], 
    'Revenue': [250000, 6000], 
    'Region': ['Mumbai', 'Mumbai']
})

# 2. Pune (Excel, Has Junk Rows)
sample_data_pune = pd.DataFrame({
    'Date': ['2024-01-01', '2024-01-02'], 
    'Product': ['Monitor', 'Laptop'], 
    'Units_Sold': [10, 3], 
    'Revenue': [15000, 150000], 
    'Region': ['Pune', 'Pune']
})

# 3. Delhi (Excel, Wrong Column Names)
sample_data_delhi = pd.DataFrame({
    'Date': ['2024-01-03', '2024-01-04'], 
    'Item_Name': ['Keyboard', 'Webcam'],  # Wrong Name
    'Qty': [20, 7],                       # Wrong Name
    'Amount': [20000, 14000],             # Wrong Name
    'Region': ['Delhi', 'Delhi']
})

# --- CONVERT TO BUFFERS (In Memory) ---

# Mumbai -> CSV Buffer
csv_buffer = sample_data_mumbai.to_csv(index=False).encode('utf-8')

# Pune -> Excel Buffer (With Junk Rows)
excel_buffer_pune = io.BytesIO()
with pd.ExcelWriter(excel_buffer_pune, engine='xlsxwriter') as writer:
    worksheet = writer.book.add_worksheet('Sheet1')
    worksheet.write('A1', 'System Generated Report v2.0') # Junk Row 1
    worksheet.write('A2', 'Confidential Data')            # Junk Row 2
    sample_data_pune.to_excel(writer, startrow=2, index=False, sheet_name='Sheet1')
excel_buffer_pune.seek(0)

# Delhi -> Excel Buffer (Clean structure, Bad Columns)
excel_buffer_delhi = io.BytesIO()
with pd.ExcelWriter(excel_buffer_delhi, engine='xlsxwriter') as writer:
    sample_data_delhi.to_excel(writer, index=False)
excel_buffer_delhi.seek(0)

# --- DISPLAY DOWNLOAD BUTTONS ---
col1, col2, col3 = st.columns(3)

with col1:
    st.download_button(
        label="📥 Mumbai (CSV)",
        data=csv_buffer,
        file_name="sales_mumbai.csv",
        mime="text/csv"
    )

with col2:
    st.download_button(
        label="📥 Pune (Junk Rows)",
        data=excel_buffer_pune,
        file_name="sales_pune.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        help="This file has junk rows to test the cleaning logic."
    )

with col3:
    st.download_button(
        label="📥 Delhi (Bad Cols)",
        data=excel_buffer_delhi,
        file_name="sales_delhi.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        help="This file has wrong column names (Qty instead of Units_Sold)."
    )

st.divider()

# --- 3. FILE UPLOADER ---
st.subheader("2️⃣ Upload Files to Merge")
uploaded_files = st.file_uploader("Drop your CSV or Excel files here", accept_multiple_files=True, type=['csv', 'xlsx'])

# --- MAIN LOGIC ---
if uploaded_files:
    st.success(f"📂 {len(uploaded_files)} files uploaded successfully!")
    
    if st.button("🚀 Run Automation"):
        all_clean_data = []
        progress_bar = st.progress(0)
        
        # Standard Column Mapping (Bad Name -> Good Name)
        column_mapping = {
            'Item_Name': 'Product',
            'Qty': 'Units_Sold',
            'Amount': 'Revenue'
        }

        for i, file in enumerate(uploaded_files):
            try:
                # Get filename
                filename = file.name.lower()
                df = None
                
                # --- LOGIC: File Type & Cleaning ---
                if filename.endswith('.csv'):
                    df = pd.read_csv(file)
                
                elif filename.endswith('.xlsx'):
                    # Check for "Pune" logic (Junk rows)
                    if 'pune' in filename:
                        df = pd.read_excel(file, skiprows=2)
                    else:
                        df = pd.read_excel(file)
                
                # --- LOGIC: Fix Columns ---
                if df is not None:
                    # Rename columns if they match the 'bad' names
                    df.rename(columns=column_mapping, inplace=True)
                    all_clean_data.append(df)
            
            except Exception as e:
                st.error(f"Error processing {file.name}: {e}")
            
            # Update progress bar
            progress_bar.progress((i + 1) / len(uploaded_files))

        # --- MERGE & DOWNLOAD ---
        if all_clean_data:
            master_df = pd.concat(all_clean_data, ignore_index=True)
            
            st.divider()
            st.subheader("📊 Final Cleaned Data Preview")
            st.dataframe(master_df.head(10)) # Show first 10 rows
            st.caption(f"Total Rows: {len(master_df)}")

            # --- CREATE DOWNLOAD BUTTON ---
            buffer = io.BytesIO()
            with pd.ExcelWriter(buffer, engine='xlsxwriter') as writer:
                master_df.to_excel(writer, index=False, sheet_name='Master_Data')
            buffer.seek(0)
            
            st.download_button(
                label="📥 Download Cleaned Master Report",
                data=buffer,
                file_name="Master_Sales_Report.xlsx",
                mime="application/vnd.ms-excel"
            )
        else:
            st.warning("Could not process any data.")

st.divider()

# --- 4. CONTACT ME (Bottom Section) ---
st.subheader("Need a custom tool for your business?")
st.write("I build automation tools that save hours of manual work.")
st.write("call me on +91 8805491879")

# Replace this with your actual LinkedIn profile link
linkedin_url = "https://www.linkedin.com/in/suraj-khune-dataanalyst/" 

st.markdown(f"""
<a href="{linkedin_url}" target="_blank">
    <button style="
        background-color:#0077b5; 
        color:white; 
        border:none; 
        padding:10px 20px; 
        border-radius:5px; 
        font-size:16px; 
        font-weight: bold;
        cursor:pointer;">
        Connect on LinkedIn
    </button>
</a>
""", unsafe_allow_html=True)