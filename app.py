import streamlit as st
import json
from agent import investigate_incident, mask_sensitive_data

# Page Config
st.set_page_config(page_title="AutoSense AI - Root Cause Investigator", page_icon="🛡️", layout="wide")

# Header
st.title("🛡️ AutoSense AI: Autonomous Root Cause Investigator")
st.markdown("**FedEx SMART Center Hackathon (Shaastra 2027) | Level 1: Read-Only Diagnostic Agent**")
st.info("🔒 **Safety Mode Active:** Read-Only Investigation. No automated mutations or system changes are permitted.")

# Load Sample Logs
with open("sample_logs.json", "r") as f:
    sample_incidents = json.load(f)

# Sidebar - Incident Selection
st.sidebar.header("📂 Incident Input Source")
input_mode = st.sidebar.radio("Choose Input Mode:", ["Select Simulated Incident", "Paste Custom / Hidden Logs"])

incident_to_analyze = None

if input_mode == "Select Simulated Incident":
    selected_key = st.sidebar.selectbox("Choose Incident Scenario:", list(sample_incidents.keys()))
    incident_to_analyze = sample_incidents[selected_key]
    
    st.subheader(f"🚨 Alert: {incident_to_analyze['alert_signal']}")
    with st.expander("📄 View Raw System Telemetry & Logs (Masked)", expanded=True):
        safe_preview = mask_sensitive_data(json.dumps(incident_to_analyze, indent=2))
        st.code(safe_preview, language="json")
else:
    st.subheader("🧪 Test with Custom / Unseen Incident Logs")
    custom_alert = st.text_input("Alert Signal:", "CRITICAL: Data Warehouse Sync Failed")
    custom_logs = st.text_area("Paste Raw Logs (one per line):", "12:01:10 ERROR [DBConnector] Connection refused on port 5432\n12:01:12 CRITICAL [ETL] Pipeline aborted.")
    custom_changes = st.text_input("Recent Changes (Optional):", "Firewall rules updated 10 mins ago.")
    
    incident_to_analyze = {
        "alert_signal": custom_alert,
        "logs": custom_logs.split("\n"),
        "recent_changes": custom_changes,
        "past_incidents": "Unknown"
    }

# Run Investigation Button
if st.button("🔍 Run Autonomous Investigation", type="primary"):
    with st.spinner("🤖 AI Agent is observing logs, checking recent changes, and correlating evidence..."):
        try:
            diagnosis = investigate_incident(incident_to_analyze)
            
            st.success("✅ Root Cause Investigation Complete!")
            
            # Top Metrics Row
            col1, col2, col3 = st.columns(3)
            col1.metric("Failure Category", diagnosis.get("failure_category", "Unknown"))
            col2.metric("Affected Component", diagnosis.get("where_it_happened", "Unknown"))
            col3.metric("Confidence Score", f"{diagnosis.get('confidence_score', 0)}%")
            
            # Main Diagnosis Card
            st.markdown("### 🧠 Diagnosis Summary")
            st.write(f"**What Happened:** {diagnosis.get('what_happened')}")
            st.warning(f"**Root Cause (Why):** {diagnosis.get('root_cause')}")
            
            # Evidence & Reasoning Columns
            c1, c2 = st.columns(2)
            with c1:
                st.markdown("### 📌 Supporting Log Evidence")
                for ev in diagnosis.get("evidence", []):
                    st.code(ev, language="text")
                    
            with c2:
                st.markdown("### 🪜 Agent Reasoning Trace")
                for step in diagnosis.get("reasoning_steps", []):
                    st.write(f"- {step}")
                    
        except Exception as e:
            st.error(f"Error during investigation: {e}")
