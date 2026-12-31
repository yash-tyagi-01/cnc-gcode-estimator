import streamlit as st
from gcode_engine import generate_facing_gcode
from cost_engine import calculate_machining_cost
from utils import plot_toolpath

st.set_page_config(page_title="CNC G-Code Generator", layout="wide")

st.title("⚙️ CNC G-Code Generator & Cost Estimator")
st.write("Automated toolpath generation and cost estimation for 2.5D facing operations.")

# Sidebar - Inputs
st.sidebar.header("Input Parameters")

material = st.sidebar.selectbox("Material", ["Aluminum 6061", "Mild Steel", "Stainless 304"])
densities = {"Aluminum 6061": 2.7, "Mild Steel": 7.85, "Stainless 304": 8.0}
material_density = densities[material]

st.sidebar.subheader("Part Dimensions (mm)")
length = st.sidebar.number_input("Length (X)", value=100.0, step=10.0)
width = st.sidebar.number_input("Width (Y)", value=50.0, step=10.0)
depth = st.sidebar.number_input("Depth (Z)", value=2.0, step=0.5)

st.sidebar.subheader("Tooling & Feeds")
tool_dia = st.sidebar.number_input("Tool Diameter (mm)", value=10.0, step=1.0)
stepdown = st.sidebar.number_input("Stepdown Depth (mm)", value=1.0, step=0.5)
feed_rate = st.sidebar.number_input("Feed Rate (mm/min)", value=500.0, step=50.0)
spindle_speed = st.sidebar.number_input("Spindle Speed (RPM)", value=2000, step=100)

st.sidebar.subheader("Cost Parameters")
hourly_rate = st.sidebar.number_input("Machine Hourly Rate (₹/hr)", value=1200.0, step=100.0)
material_cost_per_kg = st.sidebar.number_input("Material Cost (₹/kg)", value=450.0, step=50.0)

# Run logic
est_time, mat_cost, total_cost = calculate_machining_cost(
    length, width, depth, stepdown, feed_rate, hourly_rate, material_cost_per_kg, material_density
)

gcode_text = generate_facing_gcode(length, width, depth, stepdown, feed_rate, spindle_speed, tool_dia)

# Layout
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📊 Cost & Time Summary")
    st.metric("Estimated Machining Time", f"{est_time} min")
    st.metric("Raw Material Cost", f"₹{mat_cost}")
    st.metric("Total Estimated Cost", f"₹{total_cost}")
    
    st.subheader("🗺️ Toolpath Preview")
    fig = plot_toolpath(length, width, tool_dia)
    st.pyplot(fig)

with col2:
    st.subheader("💻 Generated G-Code")
    st.code(gcode_text, language="gcode")
    
    st.download_button(
        label="📥 Download G-Code (.nc)",
        data=gcode_text,
        file_name="facing_operation.nc",
        mime="text/plain"
    )