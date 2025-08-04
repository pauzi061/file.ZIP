
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

# =======================
# STREAMLIT APP CONFIG
# =======================
st.set_page_config(layout="wide")
st.title("📦 Material Planning Dashboard for Inventory Management")

# ===== FILE UPLOAD =====
st.sidebar.header("Upload Excel File")
uploaded_file = st.sidebar.file_uploader("Upload your Excel file", type=["xlsx"])

if uploaded_file:
    try:
        # Membaca sheet
        sales_data = pd.read_excel(uploaded_file, sheet_name="Monthly Data")
        inventory_items = pd.read_excel(uploaded_file, sheet_name="Inventory Items")
        payable_aging = pd.read_excel(uploaded_file, sheet_name="Payable Aging")
    except:
        st.error("Pastikan file memiliki sheet bernama: 'Monthly Data', 'Inventory Items', dan 'Payable Aging'")
        st.stop()
else:
    # Sample data jika tidak upload
    sales_data = pd.DataFrame({
        'Month': ['Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec', 'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
        'Sales': [13600, 9800, 13400, 13800, 14700, 12500, 10700, 10400, 12000, 10900, 10885, 12300],
        'Inventory': [6700, 8500, 8770, 9300, 9100, 8700, 9700, 9500, 8765, 7885, 7820, 8760],
        'Turnover': [11, 6, 9, 8, 10, 6, 4, 3, 6, 4, 9, 6]
    })

    inventory_items = pd.DataFrame({
        'Item': ['Item 1', 'Item 2', 'Item 3', 'Item 4', 'Item 5'],
        'Value': [3500, 1700, 1568, 1050, 870]
    })

    payable_aging = pd.DataFrame({
        'Range': ['< 20 Days', '< 70 Days', '< 80 Days', '< 60 Days'],
        'Amount': [260, 190, 130, 70]
    })

# =======================
# KPI SECTION
# =======================
st.markdown("### Key Metrics")
kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)
kpi1.metric("Sales", f"{sales_data['Sales'].sum():,.0f}")
kpi2.metric("Inventory", f"{sales_data['Inventory'].iloc[-1]:,.0f}")
kpi3.metric("Upcoming Inventory", "900")
kpi4.metric("No. of Supplier", "30")
kpi5.metric("Account Payable", "950")

st.markdown("---")

# ===== FILTER =====
months = sales_data['Month'].unique()
selected_months = st.multiselect("Filter by Month", months, default=months)

filtered_data = sales_data[sales_data['Month'].isin(selected_months)]

# ===== Sales & Inventory Turnover Chart =====
st.markdown("### Sales, Inventory, and Turnover")

fig1 = go.Figure()
fig1.add_trace(go.Bar(x=filtered_data['Month'], y=filtered_data['Sales'], name='Sales', marker_color='tomato'))
fig1.add_trace(go.Bar(x=filtered_data['Month'], y=filtered_data['Inventory'], name='Inventory', marker_color='midnightblue'))
fig1.add_trace(go.Scatter(x=filtered_data['Month'], y=filtered_data['Turnover'], name='Turnover',
                          mode='lines+markers', line=dict(color='orange', width=3)))

fig1.update_layout(barmode='group', yaxis_title='Value', title='Sales & Inventory Turnover',
                   legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
st.plotly_chart(fig1, use_container_width=True)

# ===== Inventory Value by Item =====
st.markdown("### Inventory Value by Item")
fig2 = px.bar(inventory_items.sort_values(by="Value"), x='Value', y='Item', orientation='h', text='Value', color='Item')
fig2.update_layout(showlegend=False, height=300)
st.plotly_chart(fig2, use_container_width=True)

# ===== Inventory Trend & Gauges =====
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### Days Inventory Outstanding")
    fig3 = go.Figure(go.Indicator(
        mode="gauge+number",
        value=50,
        gauge={'axis': {'range': [0, 150]}, 'bar': {'color': "black"}, 'steps': [
            {'range': [0, 50], 'color': "lightgray"},
            {'range': [50, 150], 'color': "salmon"}
        ]},
    ))
    st.plotly_chart(fig3, use_container_width=True)

with col2:
    st.markdown("### Inventory Trend")
    fig4 = px.line(sales_data, x='Month', y='Inventory', markers=True)
    st.plotly_chart(fig4, use_container_width=True)

with col3:
    st.markdown("### Days Payable Outstanding")
    fig5 = go.Figure(go.Indicator(
        mode="gauge+number",
        value=50,
        gauge={'axis': {'range': [0, 150]}, 'bar': {'color': "black"}, 'steps': [
            {'range': [0, 50], 'color': "lightgray"},
            {'range': [50, 150], 'color': "salmon"}
        ]},
    ))
    st.plotly_chart(fig5, use_container_width=True)

# ===== Payable Aging =====
st.markdown("### Payable Aging")
fig6 = px.bar(payable_aging, x='Range', y='Amount', text='Amount', color='Range')
fig6.update_layout(showlegend=False)
st.plotly_chart(fig6, use_container_width=True)
