# 🛡️ AutoSense AI: Autonomous Root Cause Investigator
**IITM FedEx SMART Center Hackathon (Shaastra 2027) — Level 1 Submission**  
**Team:** AegisOps

## 📌 Overview
**AutoSense AI** is a strictly **Read-Only Autonomous Diagnostic Agent** built for self-healing data platforms. When an operational anomaly or alert occurs, the agent ingests telemetry logs, recent configuration changes, and historical incident records to identify **What** happened, **Where** it failed, **Why** it occurred (Root Cause), and a calibrated **Confidence Score** backed by verbatim log evidence.

## ✨ Key Features
- **Zero Hard-Coding:** Generalizes across diverse data platform failures (Schema Mismatches, API Rate Limits, Transient Spikes/False Alarms, and unseen custom logs).
- **Read-Only Safety:** Operates without mutating production infrastructure (Level 1 compliant).
- **Security & Secret Masking:** Automatically strips sensitive credentials (`API_KEY`, tokens, passwords) via regex before LLM reasoning.
- **Anti-Hallucination Guardrails:** Enforces exact log line citations and flags low-confidence diagnostics (`< 40%`) as *Insufficient Evidence* rather than guessing.

## 🚀 How to Run Locally
1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd FedXHacthon
   ```
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Set up your Gemini API Key:**
   Create a `.env` file in the root directory and add:
   ```text
   GEMINI_API_KEY=your_google_gemini_api_key
   ```
4. **Launch the Streamlit Dashboard:**
   ```bash
   streamlit run app.py
   ```
