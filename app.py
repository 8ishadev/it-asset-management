import streamlit as st
import pandas as pd
import os
import plotly.express as px

st.set_page_config(page_title="IT Asset Management", layout="wide")

st.title("🖥IT Infrastructure Asset Management System")

file_path = "assets.csv"

# Load or Create CSV
if os.path.exists(file_path):
    df = pd.read_csv(file_path)
else:
    df = pd.DataFrame(columns=["Asset_ID", "Asset_Name", "Asset_Type", "Serial_Number", "Assigned_To", "Status"])
    df.to_csv(file_path, index=False)

# Sidebar Navigation
menu = st.sidebar.radio("Navigation", 
                        ["📊 Dashboard", 
                         "➕ Add Asset", 
                         "📋 View Assets", 
                         "👤 Assign Asset", 
                         "❌ Delete Asset"])

# ================= DASHBOARD =================
if menu == "📊 Dashboard":

    st.subheader("Infrastructure Overview")

    total_assets = len(df)
    assigned_assets = len(df[df["Status"] == "Assigned"])
    available_assets = len(df[df["Status"] == "Available"])

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Assets", total_assets)
    col2.metric("Assigned Assets", assigned_assets)
    col3.metric("Available Assets", available_assets)

    st.markdown("---")

    if not df.empty:
        fig = px.pie(df, names="Asset_Type", title="Asset Distribution by Type")
        st.plotly_chart(fig, use_container_width=True)

        fig2 = px.histogram(df, x="Asset_Type", color="Status", title="Asset Status by Type")
        st.plotly_chart(fig2, use_container_width=True)

# ================= ADD ASSET =================
elif menu == "➕ Add Asset":

    st.subheader("Add New Asset")

    with st.form("asset_form"):
        asset_id = st.text_input("Asset ID")
        asset_name = st.text_input("Asset Name")
        asset_type = st.selectbox("Asset Type", 
                                  ["Laptop", "Desktop", "Server", "Router", "Switch"])
        serial_number = st.text_input("Serial Number")

        submit = st.form_submit_button("Add Asset")

        if submit:
            new_data = pd.DataFrame([[asset_id, asset_name, asset_type, serial_number, "Not Assigned", "Available"]],
                                    columns=df.columns)

            df = pd.concat([df, new_data], ignore_index=True)
            df.to_csv(file_path, index=False)

            st.success("✅ Asset Added Successfully!")

# ================= VIEW ASSETS =================
elif menu == "📋 View Assets":

    st.subheader("Asset Inventory")

    search = st.text_input("Search Asset")
    if search:
        filtered_df = df[df.apply(lambda row: search.lower() in row.astype(str).str.lower().to_string(), axis=1)]
        st.dataframe(filtered_df, use_container_width=True)
    else:
        st.dataframe(df, use_container_width=True)

# ================= ASSIGN ASSET =================
elif menu == "👤 Assign Asset":

    st.subheader("Assign Asset to Employee")

    if not df.empty:
        asset_ids = df["Asset_ID"].tolist()
        selected_id = st.selectbox("Select Asset ID", asset_ids)
        employee_name = st.text_input("Employee Name")

        if st.button("Assign Asset"):
            df.loc[df["Asset_ID"] == selected_id, "Assigned_To"] = employee_name
            df.loc[df["Asset_ID"] == selected_id, "Status"] = "Assigned"
            df.to_csv(file_path, index=False)

            st.success("✅ Asset Assigned Successfully!")

# ================= DELETE ASSET =================
elif menu == "❌ Delete Asset":

    st.subheader("Delete Asset")

    if not df.empty:
        asset_ids = df["Asset_ID"].tolist()
        selected_id = st.selectbox("Select Asset ID to Delete", asset_ids)

        if st.button("Delete Asset"):
            df = df[df["Asset_ID"] != selected_id]
            df.to_csv(file_path, index=False)

            st.warning("⚠ Asset Deleted Successfully!")