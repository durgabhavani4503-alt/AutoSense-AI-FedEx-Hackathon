import streamlit as st
import json
from agent import investigate_incident, mask_sensitive_data

st.set_page_config(page_title="AutoSense AI - Incident Intelligence Agent", page_icon="🛡️", layout="wide")

st.title("🛡️ AutoSense AI: Autonomous Incident Intelligence Agent")
st.markdown("**IITM FedEx SMART Center Hackathon (Shaastra 2027) | Team AegisOps**")
st.info("🔒 **Read-Only Guardrail Active:** Strictly observational diagnosis. Untrusted logs are sandboxed against prompt injections and masked for PII/secrets.")

with open("sample_logs.json", "r") as f:
    sample_incidents = json.load(f)

st.sidebar.header("📂 Telemetry Input Source")
input_mode = st.sidebar.radio("Select Source:", ["Simulated Incidents", "Custom / Hidden Logs (Judge Test)"])

incident_to_analyze = None

if input_mode == "Simulated Incidents":
    selected_key = st.sidebar.selectbox("Choose Incident:", list(sample_incidents.keys()))
    incident_to_analyze = sample_incidents[selected_key]
    
    st.subheader(f"🚨 Signal: {incident_to_analyze['alert_signal']}")
    with st.expander("📄 View Masked Telemetry & Logs", expanded=False):
        st.code(mask_sensitive_data(json.dumps(incident_to_analyze, indent=2)), language="json")
else:
    st.subheader("🧪 Live Judge Test: Custom / Unseen Incident Logs")
    custom_alert = st.text_input("Alert Signal:", "CRITICAL: Data Warehouse Sync Failed")
    custom_logs = st.text_area("Paste Raw Logs (one per line):", "12:01:10 ERROR [DBConnector] Connection refused on port 5432\n12:01:12 CRITICAL [ETL] Pipeline aborted.")
    custom_changes = st.text_input("Recent Config / Code Changes:", "Firewall rules updated 10 mins ago.")
    
    incident_to_analyze = {
        "alert_signal": custom_alert,
        "logs": custom_logs.split("\n"),
        "recent_changes": custom_changes,
        "past_incidents": "Unknown"
    }

if st.button("🔍 Run Autonomous Investigation", type="primary"):
    with st.spinner("🤖 Observing telemetry, building hypotheses, and verifying causal chain..."):
        try:
            diagnosis = investigate_incident(incident_to_analyze)
            usage = diagnosis.pop("_usage_declaration", {})
            
            st.success("✅ Investigation & Root Cause Diagnosis Complete!")
            
            # Top Metrics
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Failure Domain", diagnosis.get("failure_category", "Unknown"))
            col2.metric("Severity", diagnosis.get("severity", "Unknown"))
            col3.metric("Affected Service", diagnosis.get("where_it_happened", "Unknown"))
            col4.metric("Confidence", f"{diagnosis.get('confidence_score', 0)}%")
            
            # Causal Chain & Root Cause
            st.markdown("### 🧠 Diagnosis & Causal Chain")
            st.write(f"**What Happened:** {diagnosis.get('what_happened')}")
            st.info(f"**Causal Chain:** {diagnosis.get('causal_chain')}")
            st.warning(f"**Root Cause:** {diagnosis.get('root_cause')}")
            
            if diagnosis.get("missing_evidence"):
                st.error(f"⚠️ **Missing Evidence / Uncertainty Note:** {', '.join(diagnosis.get('missing_evidence'))}")
            
            # Timeline, Evidence & Reasoning
            c1, c2 = st.columns(2)
            with c1:
                st.markdown("### ⏱️ Reconstructed Timeline")
                for t in diagnosis.get("timeline", []):
                    st.write(f"• {t}")
                st.markdown("### 📌 Verbatim Log Evidence")
                for ev in diagnosis.get("evidence", []):
                    st.code(ev, language="text")
                    
            with c2:
                st.markdown("### 🪜 Agent Reasoning Trace")
                for step in diagnosis.get("reasoning_steps", []):
                    st.write(f"- {step}")
                
                st.markdown("### 📊 Usage & Model Declaration")
                st.json(usage)
            
            # Download Trace JSON
            st.download_button(
                label="📥 Download Diagnostic Trace (JSON)",
                data=json.dumps({"diagnosis": diagnosis, "usage_declaration": usage}, indent=2),
                file_name="autosense_diagnostic_trace.json",
                mime="application/json"
            )
                    
        except Exception as e:
            st.error(f"Error during investigation: {e}")
