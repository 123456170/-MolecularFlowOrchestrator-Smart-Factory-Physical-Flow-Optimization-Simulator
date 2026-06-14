import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px

# ---------------------------
# Title & Description
# ---------------------------
st.set_page_config(page_title="MolecularFlowOrchestrator", layout="wide")

st.title("⚛️ MolecularFlowOrchestrator")
st.subheader("Smart Factory Physical Flow Optimization Simulator")

st.markdown("""
This prototype simulates:
- Material flow efficiency
- Energy consumption
- Heat distribution
- Waste/byproduct generation
- Multi-objective optimization suggestions
""")

# ---------------------------
# Sidebar Controls
# ---------------------------
st.sidebar.header("Factory Parameters")

throughput = st.sidebar.slider("Throughput Level", 50, 200, 120)
energy_efficiency = st.sidebar.slider("Energy Efficiency (%)", 40, 100, 75)
waste_factor = st.sidebar.slider("Waste Generation Factor", 1, 100, 30)
heat_load = st.sidebar.slider("Heat Load Index", 10, 200, 90)

# ---------------------------
# Simulated Digital Twin Data
# ---------------------------
np.random.seed(42)

time = np.arange(1, 51)

material_flow = throughput + np.random.normal(0, 5, 50)
energy_usage = (100 - energy_efficiency) + np.random.normal(0, 3, 50)
waste_output = waste_factor + np.random.normal(0, 4, 50)
heat_distribution = heat_load + np.random.normal(0, 6, 50)

df = pd.DataFrame({
    "Time": time,
    "Material Flow": material_flow,
    "Energy Usage": energy_usage,
    "Waste Output": waste_output,
    "Heat Load": heat_distribution
})

# ---------------------------
# Metrics Panel
# ---------------------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("Avg Material Flow", f"{df['Material Flow'].mean():.2f}")
col2.metric("Avg Energy Usage", f"{df['Energy Usage'].mean():.2f}")
col3.metric("Avg Waste Output", f"{df['Waste Output'].mean():.2f}")
col4.metric("Avg Heat Load", f"{df['Heat Load'].mean():.2f}")

# ---------------------------
# Charts
# ---------------------------
st.markdown("## 📊 Real-Time Process Simulation")

fig1 = px.line(df, x="Time", y="Material Flow", title="Material Flow Over Time")
fig2 = px.line(df, x="Time", y="Energy Usage", title="Energy Usage Over Time")
fig3 = px.line(df, x="Time", y="Waste Output", title="Waste Generation Over Time")
fig4 = px.line(df, x="Time", y="Heat Load", title="Heat Distribution Over Time")

st.plotly_chart(fig1, use_container_width=True)
st.plotly_chart(fig2, use_container_width=True)
st.plotly_chart(fig3, use_container_width=True)
st.plotly_chart(fig4, use_container_width=True)

# ---------------------------
# Optimization Logic (Simple Heuristic)
# ---------------------------
st.markdown("## 🧠 Optimization Engine (Simulated Recommendations)")

if energy_efficiency < 70:
    st.warning("Increase energy efficiency to reduce cost and emissions.")

if waste_factor > 60:
    st.warning("High waste detected — suggest recalibrating production lines.")

if heat_load > 120:
    st.error("Thermal overload risk — activate cooling reroute protocol.")

if throughput > 160:
    st.info("High throughput may impact quality control stability.")

st.success("Multi-objective balance: Adjust sliders to find optimal equilibrium between throughput, energy, waste, and heat.")

# ---------------------------
# Sustainability Score
# ---------------------------
score = (
    (energy_efficiency * 0.3)
    + (200 - waste_factor) * 0.3
    + (200 - heat_load) * 0.2
    + (throughput * 0.2)
)

st.markdown("## 🌱 Sustainability Score")
st.progress(int(score % 100))
st.write(f"Score: {score:.2f} / 100 (normalized view)")