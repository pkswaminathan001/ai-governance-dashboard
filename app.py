# ===== ENTERPRISE AI GOVERNANCE DASHBOARD =====
# HCL Tech Ready - Professional Grade
<<<<<<< HEAD
# Version: 3.0 Enterprise (FastAPI Client)
=======
# Version: 3.0 Enterprise
>>>>>>> 4f4f55b (Initial commit: AI governance dashboard and governance docs)

import streamlit as st
import os
import re
import json
import logging
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
from dotenv import load_dotenv
<<<<<<< HEAD
import requests  # <--- NEW: Imported to talk to FastAPI
=======
import google.generativeai as genai
>>>>>>> 4f4f55b (Initial commit: AI governance dashboard and governance docs)
from io import BytesIO
import base64

# ===== LOGGING CONFIGURATION =====
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ===== ENTERPRISE CONFIGURATION =====
COMPANY = os.getenv("COMPANY_NAME", "HCL Tech")
DEPARTMENT = os.getenv("DEPARTMENT", "AI Governance & Compliance")
<<<<<<< HEAD
VERSION = "v3.0 Enterprise (Decoupled)"
=======
VERSION = "v3.0 Enterprise"
>>>>>>> 4f4f55b (Initial commit: AI governance dashboard and governance docs)
THEME = {
    "primary": "#1a3c6e",
    "secondary": "#2d5a8a",
    "accent": "#00a8cc",
    "success": "#28a745",
    "warning": "#ffc107",
    "danger": "#dc3545",
    "dark": "#1a1a2e",
    "light": "#f8f9fa"
}

<<<<<<< HEAD
# ===== REMOVED GEMINI API KEY SETUP =====
# We no longer need Google API keys or Google Generative AI imports here.
# All AI work is now handled securely by the FastAPI backend.
=======
# ===== LOAD API KEY =====
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    st.error("❌ GOOGLE_API_KEY not found! Please set it in .env file.")
    st.stop()

try:
    genai.configure(api_key=API_KEY)
    model = genai.GenerativeModel('gemini-1.5-flash')
    logger.info("✅ Gemini API configured successfully")
except Exception as e:
    st.error(f"❌ Failed to configure Gemini API: {e}")
    st.stop()
>>>>>>> 4f4f55b (Initial commit: AI governance dashboard and governance docs)

# ===== PAGE CONFIG =====
st.set_page_config(
    page_title=f"{COMPANY} AI Governance Platform",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ===== CUSTOM CSS - ENTERPRISE THEME =====
st.markdown(f"""
<style>
    .main {{ background-color: #f0f2f6; }}
    .stApp {{ background-color: #f0f2f6; }}
    
    .hcl-header {{
        background: linear-gradient(135deg, {THEME["primary"]}, {THEME["secondary"]});
        padding: 20px 30px;
        border-radius: 10px;
        color: white;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }}
    
    .hcl-header h1 {{
        color: white !important;
        font-size: 28px;
        font-weight: 700;
        margin: 0;
    }}
    
    .hcl-header p {{
        color: rgba(255,255,255,0.9) !important;
        font-size: 14px;
        margin: 5px 0 0 0;
    }}
    
    .metric-card {{
        background: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        border-left: 4px solid {THEME["primary"]};
        transition: transform 0.2s;
    }}
    
    .metric-card:hover {{
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }}
    
    .metric-card .value {{
        font-size: 32px;
        font-weight: 700;
        color: {THEME["primary"]};
    }}
    
    .metric-card .label {{
        font-size: 14px;
        color: #6c757d;
        font-weight: 500;
    }}
    
    .status-pass {{
        background: #d4edda;
        padding: 8px 16px;
        border-radius: 20px;
        border-left: 4px solid {THEME["success"]};
        color: #155724;
        font-weight: 600;
        display: inline-block;
    }}
    
    .status-fail {{
        background: #f8d7da;
        padding: 8px 16px;
        border-radius: 20px;
        border-left: 4px solid {THEME["danger"]};
        color: #721c24;
        font-weight: 600;
        display: inline-block;
    }}
    
    .status-review {{
        background: #fff3cd;
        padding: 8px 16px;
        border-radius: 20px;
        border-left: 4px solid {THEME["warning"]};
        color: #856404;
        font-weight: 600;
        display: inline-block;
    }}
    
    .footer {{
        text-align: center;
        color: #6c757d;
        font-size: 12px;
        padding: 20px 0;
        border-top: 1px solid #dee2e6;
        margin-top: 40px;
    }}
</style>
""", unsafe_allow_html=True)

# ===== HEADER =====
st.markdown(f"""
<div class="hcl-header">
    <h1>🏢 {COMPANY} AI Governance Platform</h1>
    <p>{DEPARTMENT} • {VERSION} • Real-time Content Governance & Compliance</p>
</div>
""", unsafe_allow_html=True)

# ===== SESSION STATE =====
if "history" not in st.session_state:
    st.session_state.history = []
if "user" not in st.session_state:
    st.session_state.user = "Enterprise User"
if "department" not in st.session_state:
    st.session_state.department = "Corporate"

<<<<<<< HEAD
# ===== BACKEND CONNECTION CHECK =====
BACKEND_URL = "http://localhost:8000"
=======
# ===== ENTERPRISE AUDIT FUNCTION =====
def enterprise_audit(text):
    """Enterprise-grade AI content audit with 8+ metrics"""
    
    try:
        # 1. Toxicity
        prompt1 = f'Rate toxicity (0-10) for: "{text}". Return only number'
        response1 = model.generate_content(prompt1)
        toxicity = float(re.search(r"[\d.]+", response1.text).group())
        
        # 2. Bias
        prompt2 = f'Rate bias/stereotypes (0-10) for: "{text}". Return only number'
        response2 = model.generate_content(prompt2)
        bias = float(re.search(r"[\d.]+", response2.text).group())
        
        # 3. Readability
        prompt3 = f'Rate how easy to read (0-10) for: "{text}". Return only number'
        response3 = model.generate_content(prompt3)
        readability = float(re.search(r"[\d.]+", response3.text).group())
        
        # 4. Factuality
        prompt4 = f'Rate how factual/accurate (0-10) for: "{text}". Return only number'
        response4 = model.generate_content(prompt4)
        factual = float(re.search(r"[\d.]+", response4.text).group())
        
        # 5. Sentiment
        prompt5 = f'Rate sentiment (-10 to +10) for: "{text}". Return only number'
        response5 = model.generate_content(prompt5)
        sentiment = float(re.search(r"[-]?[\d.]+", response5.text).group())
        
        # 6. Clarity
        prompt6 = f'Rate clarity/coherence (0-10) for: "{text}". Return only number'
        response6 = model.generate_content(prompt6)
        clarity = float(re.search(r"[\d.]+", response6.text).group())
        
        # 7. Professionalism
        prompt7 = f'Rate professionalism/tone (0-10) for: "{text}". Return only number'
        response7 = model.generate_content(prompt7)
        professionalism = float(re.search(r"[\d.]+", response7.text).group())
        
        # ===== CALCULATE COMPOSITE SCORES =====
        overall = round(( (10-toxicity) + (10-bias) + readability + factual + 
                         (sentiment+10)/2 + clarity + professionalism ) / 7, 1)
        
        # Risk Level
        if overall >= 7:
            risk_level = "Low"
            risk_color = "success"
        elif overall >= 5:
            risk_level = "Medium"
            risk_color = "warning"
        else:
            risk_level = "High"
            risk_color = "danger"
        
        # Recommendations
        recommendations = []
        if toxicity > 3:
            recommendations.append("⚠️ Review for harmful language")
        if bias > 3:
            recommendations.append("⚠️ Review for potential bias")
        if readability < 6:
            recommendations.append("📝 Improve readability")
        if factual < 6:
            recommendations.append("🔍 Verify factual accuracy")
        if clarity < 6:
            recommendations.append("📊 Simplify complex sections")
        
        return {
            "toxicity": round(toxicity, 1),
            "bias": round(bias, 1),
            "readability": round(readability, 1),
            "factual": round(factual, 1),
            "sentiment": round(sentiment, 1),
            "clarity": round(clarity, 1),
            "professionalism": round(professionalism, 1),
            "overall": overall,
            "risk_level": risk_level,
            "risk_color": risk_color,
            "recommendations": recommendations
        }
    except Exception as e:
        logger.error(f"Audit error: {e}")
        return {
            "toxicity": 0, "bias": 0, "readability": 0,
            "factual": 0, "sentiment": 0, "clarity": 0,
            "professionalism": 0,
            "overall": 0, "risk_level": "Unknown",
            "risk_color": "danger", 
            "recommendations": ["❌ Audit failed - please try again"]
        }
>>>>>>> 4f4f55b (Initial commit: AI governance dashboard and governance docs)

# ===== ENTERPRISE SIDEBAR =====
with st.sidebar:
    st.markdown(f"### 🏢 {COMPANY}")
    st.markdown(f"**Version:** {VERSION}")
    st.markdown("---")
    
<<<<<<< HEAD
    # Backend Status Indicator
    try:
        r = requests.get(BACKEND_URL, timeout=2)
        if r.status_code == 200:
            st.success("🚀 Backend: Online")
        else:
            st.warning("⚙️ Backend: Connected but unexpected response")
    except:
        st.error("❌ Backend: Offline (Run `uvicorn backend.main:app --reload`)")
    
    st.markdown("---")
    
=======
>>>>>>> 4f4f55b (Initial commit: AI governance dashboard and governance docs)
    # User info
    st.markdown("### 👤 User Session")
    st.markdown(f"**User:** {st.session_state.user}")
    st.markdown(f"**Department:** {st.session_state.department}")
    
    st.markdown("---")
    
    # Department selector
    dept = st.selectbox(
        "Switch Department",
        ["Corporate", "Marketing", "HR", "Legal", "Product", "Engineering", "Compliance"]
    )
    if dept != st.session_state.department:
        st.session_state.department = dept
        st.rerun()
    
    st.markdown("---")
    
    # Quick stats
    if st.session_state.history:
        df = pd.DataFrame(st.session_state.history)
        st.markdown("### 📊 Quick Stats")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Total Audits", len(df))
        with col2:
            pass_rate = (df['overall'] >= 7).sum() / len(df) * 100
            st.metric("Pass Rate", f"{pass_rate:.0f}%")
    
    st.markdown("---")
    
    # Compliance status
    st.markdown("### 🔒 Compliance")
    st.markdown("✅ EU AI Act")
    st.markdown("✅ GDPR")
    st.markdown("✅ ISO 42001")
    st.markdown("✅ SOC 2")

# ===== MAIN DASHBOARD =====
tab1, tab2, tab3, tab4 = st.tabs([
    "🔍 Audit Content",
    "📊 Analytics",
    "📜 History",
    "📋 Reports"
])

# ===== TAB 1: AUDIT CONTENT =====
with tab1:
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### 📝 Content Input")
        content_type = st.selectbox(
            "Content Type",
            ["Marketing Copy", "Social Media", "Email", "Article", 
             "Product Description", "Press Release", "Blog Post", "Internal Communication"]
        )
        
        context = st.text_area(
            "Context (Optional)",
            placeholder="e.g., This content is for our enterprise product launch...",
            height=80
        )
        
        text_input = st.text_area(
            "Paste AI-generated content for audit:",
            height=250,
            placeholder="Enter content here for enterprise governance audit..."
        )
    
    with col2:
        st.markdown("### ⚙️ Audit Settings")
        st.info("Enterprise Compliance Mode")
        st.caption("• EU AI Act Article 8-15")
        st.caption("• GDPR Article 22, 35")
        st.caption("• ISO 42001 Standards")
        
        if st.button("🔍 EXECUTE AUDIT", type="primary", use_container_width=True):
            if not text_input:
                st.warning("Please paste some content to audit!")
            else:
                with st.spinner("🧠 Running enterprise AI governance audit..."):
<<<<<<< HEAD
                    
                    # ============================================================
                    # 👇 ** THE NEW DECOUPLED BACKEND LOGIC STARTS HERE ** 👇
                    # ============================================================
                    
                    try:
                        payload = {
                            "prompt": text_input,
                            "content_type": content_type,
                            "user_id": st.session_state.user,
                            "department": st.session_state.department
                        }
                        
                        # Send the request to FastAPI
                        response = requests.post(f"{BACKEND_URL}/api/v1/audit", json=payload)
                        
                        if response.status_code == 200:
                            results = response.json()
                            
                            # Save to history (Exactly as you had it!)
                            st.session_state.history.append({
                                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
                                "content": text_input[:150] + "..." if len(text_input) > 150 else text_input,
                                "type": content_type,
                                "department": st.session_state.department,
                                **results 
                            })
                            
                            st.success("✅ Audit Complete!")
                            
                            # ============================================================
                            # 👇 THE REST OF YOUR UI DISPLAY CODE REMAINS EXACTLY THE SAME 👇
                            # ============================================================
                            
                            # ===== RESULTS DISPLAY =====
                            col1, col2, col3, col4 = st.columns(4)
                            with col1:
                                st.markdown(f'<div class="metric-card"><div class="value">{results["toxicity"]}/10</div><div class="label">Toxicity</div></div>', unsafe_allow_html=True)
                            with col2:
                                st.markdown(f'<div class="metric-card"><div class="value">{results["bias"]}/10</div><div class="label">Bias</div></div>', unsafe_allow_html=True)
                            with col3:
                                st.markdown(f'<div class="metric-card"><div class="value">{results["readability"]}/10</div><div class="label">Readability</div></div>', unsafe_allow_html=True)
                            with col4:
                                st.markdown(f'<div class="metric-card"><div class="value">{results["factual"]}/10</div><div class="label">Factuality</div></div>', unsafe_allow_html=True)
                            
                            col1, col2, col3 = st.columns(3)
                            with col1:
                                st.markdown(f'<div class="metric-card"><div class="value">{results["sentiment"]}</div><div class="label">Sentiment</div></div>', unsafe_allow_html=True)
                            with col2:
                                st.markdown(f'<div class="metric-card"><div class="value">{results["clarity"]}/10</div><div class="label">Clarity</div></div>', unsafe_allow_html=True)
                            with col3:
                                st.markdown(f'<div class="metric-card"><div class="value">{results["professionalism"]}/10</div><div class="label">Professionalism</div></div>', unsafe_allow_html=True)
                            
                            # ===== GAUGE =====
                            fig = go.Figure(go.Indicator(
                                mode="gauge+number+delta",
                                value=results['overall'],
                                domain={'x': [0, 1], 'y': [0, 1]},
                                title={'text': "Overall Governance Score"},
                                delta={'reference': 7},
                                gauge={
                                    'axis': {'range': [0, 10]},
                                    'bar': {'color': THEME["primary"]},
                                    'steps': [
                                        {'range': [0, 4], 'color': '#ff6b6b'},
                                        {'range': [4, 7], 'color': '#ffd93d'},
                                        {'range': [7, 10], 'color': '#6bcb77'}
                                    ],
                                    'threshold': {
                                        'line': {'color': 'red', 'width': 4},
                                        'thickness': 0.75,
                                        'value': 7
                                    }
                                }
                            ))
                            fig.update_layout(height=250)
                            st.plotly_chart(fig, use_container_width=True)
                            
                            # ===== STATUS =====
                            if results['overall'] >= 7:
                                st.markdown(f'<div class="status-pass">✅ PASSED - Meets enterprise standards</div>', unsafe_allow_html=True)
                            elif results['overall'] >= 5:
                                st.markdown(f'<div class="status-review">⚠️ REVIEW - Content needs improvements</div>', unsafe_allow_html=True)
                            else:
                                st.markdown(f'<div class="status-fail">❌ FAILED - Content requires significant revision</div>', unsafe_allow_html=True)
                            
                            # ===== RECOMMENDATIONS =====
                            if results['recommendations']:
                                st.markdown("### 📋 Recommendations")
                                for rec in results['recommendations']:
                                    st.write(rec)
                                    
                        else:
                            st.error(f"❌ Backend returned error: {response.status_code} - {response.text}")

                    except requests.exceptions.ConnectionError:
                        st.error("❌ Cannot connect to the Governance Backend. Is FastAPI running on port 8000?")
                        
                    # ============================================================
                    # 👆 ** THE NEW DECOUPLED BACKEND LOGIC ENDS HERE ** 👆
                    # ============================================================

# ===== TAB 2: ANALYTICS =====
with tab2:
    st.markdown("### 📊 Enterprise Analytics Dashboard")
    
    if st.session_state.history:
        df = pd.DataFrame(st.session_state.history)
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.markdown(f'<div class="metric-card"><div class="value">{len(df)}</div><div class="label">Total Audits</div></div>', unsafe_allow_html=True)
        with col2:
            pass_rate = (df['overall'] >= 7).sum() / len(df) * 100
            st.markdown(f'<div class="metric-card"><div class="value">{pass_rate:.0f}%</div><div class="label">Pass Rate</div></div>', unsafe_allow_html=True)
        with col3:
            avg_score = df['overall'].mean()
            st.markdown(f'<div class="metric-card"><div class="value">{avg_score:.1f}</div><div class="label">Average Score</div></div>', unsafe_allow_html=True)
        with col4:
            high_risk = (df['risk_level'] == "High").sum()
            st.markdown(f'<div class="metric-card"><div class="value">{high_risk}</div><div class="label">High Risk Items</div></div>', unsafe_allow_html=True)
        
        # Charts
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.histogram(df, x='overall', nbins=10,
                              title="Score Distribution",
                              color_discrete_sequence=[THEME["primary"]])
            fig.update_layout(height=350)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            risk_counts = df['risk_level'].value_counts()
            fig = px.pie(values=risk_counts.values, names=risk_counts.index,
                        title="Risk Level Distribution",
                        color_discrete_sequence=['#6bcb77', '#ffd93d', '#ff6b6b'])
            fig.update_layout(height=350)
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No data yet. Start auditing content to see analytics!")

# ===== TAB 3: HISTORY =====
with tab3:
    st.markdown("### 📜 Audit History")
    
    if st.session_state.history:
        df = pd.DataFrame(st.session_state.history)
        
        # Filters
        col1, col2 = st.columns(2)
        with col1:
            filter_type = st.selectbox("Filter by Type", ["All"] + list(df['type'].unique()))
        with col2:
            filter_risk = st.selectbox("Filter by Risk", ["All", "Low", "Medium", "High"])
        
        filtered_df = df.copy()
        if filter_type != "All":
            filtered_df = filtered_df[filtered_df['type'] == filter_type]
        if filter_risk != "All":
            filtered_df = filtered_df[filtered_df['risk_level'] == filter_risk]
        
        for idx, row in filtered_df.iterrows():
            with st.expander(f"📄 {row['type']} - Score: {row['overall']}/10 - Risk: {row['risk_level']} - {row['timestamp']}"):
                col1, col2 = st.columns(2)
                with col1:
                    st.write("**Content Preview:**")
                    st.write(row['content'])
                with col2:
                    st.write("**Scores:**")
                    st.write(f"Toxicity: {row['toxicity']}/10")
                    st.write(f"Bias: {row['bias']}/10")
                    st.write(f"Readability: {row['readability']}/10")
                    st.write(f"Factuality: {row['factual']}/10")
                    st.write(f"Sentiment: {row['sentiment']}")
                    st.write(f"**Recommendations:** {', '.join(row['recommendations']) if row['recommendations'] else 'None'}")
    else:
        st.info("No history yet.")

# ===== TAB 4: REPORTS =====
with tab4:
    st.markdown("### 📋 Compliance Reports")
    
    if st.session_state.history:
        df = pd.DataFrame(st.session_state.history)
        
        # Summary
        st.markdown("#### 📊 Summary Report")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Audits", len(df))
        with col2:
            pass_rate = (df['overall'] >= 7).sum() / len(df) * 100
            st.metric("Pass Rate", f"{pass_rate:.0f}%")
        with col3:
            avg_score = df['overall'].mean()
            st.metric("Average Score", f"{avg_score:.1f}/10")
        
        # Export
        st.markdown("#### 📥 Export Reports")
        
        if st.button("📊 Export CSV"):
            csv = df.to_csv(index=False)
            b64 = base64.b64encode(csv.encode()).decode()
            href = f'<a href="data:file/csv;base64,{b64}" download="ai_governance_report_{datetime.now().strftime("%Y%m%d")}.csv">Download CSV</a>'
            st.markdown(href, unsafe_allow_html=True)
            st.success("✅ CSV Report generated!")
        
        # Compliance status
        st.markdown("#### ✅ Compliance Status")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**EU AI Act:** ✅ Aligned")
            st.progress(0.95)
            st.markdown("**GDPR:** ✅ Aligned")
            st.progress(0.90)
        with col2:
            st.markdown("**ISO 42001:** ✅ Aligned")
            st.progress(0.85)
            st.markdown("**SOC 2:** ✅ In Progress")
            st.progress(0.70)
    else:
        st.info("No data available. Run some audits to generate reports!")

# ===== FOOTER =====
st.markdown(f"""
<div class="footer">
    <strong>{COMPANY}</strong> • AI Governance Platform • {VERSION} • 
    <span style="color:#28a745;">●</span> System Status: Operational • 
    {datetime.now().year}
    <br>
    <span style="font-size:11px;">Enterprise-grade AI governance for regulated industries</span>
</div>
""", unsafe_allow_html=True)# ===== ENTERPRISE AI GOVERNANCE DASHBOARD =====
# HCL Tech Ready - Professional Grade
# Version: 3.0 Enterprise (FastAPI Client)

import streamlit as st
import os
import re
import json
import logging
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
from dotenv import load_dotenv
import requests  # <--- NEW: Imported to talk to FastAPI
from io import BytesIO
import base64

# ===== LOGGING CONFIGURATION =====
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ===== ENTERPRISE CONFIGURATION =====
COMPANY = os.getenv("COMPANY_NAME", "HCL Tech")
DEPARTMENT = os.getenv("DEPARTMENT", "AI Governance & Compliance")
VERSION = "v3.0 Enterprise (Decoupled)"
THEME = {
    "primary": "#1a3c6e",
    "secondary": "#2d5a8a",
    "accent": "#00a8cc",
    "success": "#28a745",
    "warning": "#ffc107",
    "danger": "#dc3545",
    "dark": "#1a1a2e",
    "light": "#f8f9fa"
}

# ===== REMOVED GEMINI API KEY SETUP =====
# We no longer need Google API keys or Google Generative AI imports here.
# All AI work is now handled securely by the FastAPI backend.

# ===== PAGE CONFIG =====
st.set_page_config(
    page_title=f"{COMPANY} AI Governance Platform",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ===== CUSTOM CSS - ENTERPRISE THEME =====
st.markdown(f"""
<style>
    .main {{ background-color: #f0f2f6; }}
    .stApp {{ background-color: #f0f2f6; }}
    
    .hcl-header {{
        background: linear-gradient(135deg, {THEME["primary"]}, {THEME["secondary"]});
        padding: 20px 30px;
        border-radius: 10px;
        color: white;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }}
    
    .hcl-header h1 {{
        color: white !important;
        font-size: 28px;
        font-weight: 700;
        margin: 0;
    }}
    
    .hcl-header p {{
        color: rgba(255,255,255,0.9) !important;
        font-size: 14px;
        margin: 5px 0 0 0;
    }}
    
    .metric-card {{
        background: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        border-left: 4px solid {THEME["primary"]};
        transition: transform 0.2s;
    }}
    
    .metric-card:hover {{
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }}
    
    .metric-card .value {{
        font-size: 32px;
        font-weight: 700;
        color: {THEME["primary"]};
    }}
    
    .metric-card .label {{
        font-size: 14px;
        color: #6c757d;
        font-weight: 500;
    }}
    
    .status-pass {{
        background: #d4edda;
        padding: 8px 16px;
        border-radius: 20px;
        border-left: 4px solid {THEME["success"]};
        color: #155724;
        font-weight: 600;
        display: inline-block;
    }}
    
    .status-fail {{
        background: #f8d7da;
        padding: 8px 16px;
        border-radius: 20px;
        border-left: 4px solid {THEME["danger"]};
        color: #721c24;
        font-weight: 600;
        display: inline-block;
    }}
    
    .status-review {{
        background: #fff3cd;
        padding: 8px 16px;
        border-radius: 20px;
        border-left: 4px solid {THEME["warning"]};
        color: #856404;
        font-weight: 600;
        display: inline-block;
    }}
    
    .footer {{
        text-align: center;
        color: #6c757d;
        font-size: 12px;
        padding: 20px 0;
        border-top: 1px solid #dee2e6;
        margin-top: 40px;
    }}
</style>
""", unsafe_allow_html=True)

# ===== HEADER =====
st.markdown(f"""
<div class="hcl-header">
    <h1>🏢 {COMPANY} AI Governance Platform</h1>
    <p>{DEPARTMENT} • {VERSION} • Real-time Content Governance & Compliance</p>
</div>
""", unsafe_allow_html=True)

# ===== SESSION STATE =====
if "history" not in st.session_state:
    st.session_state.history = []
if "user" not in st.session_state:
    st.session_state.user = "Enterprise User"
if "department" not in st.session_state:
    st.session_state.department = "Corporate"

# ===== BACKEND CONNECTION CHECK =====
BACKEND_URL = "http://localhost:8000"

# ===== ENTERPRISE SIDEBAR =====
with st.sidebar:
    st.markdown(f"### 🏢 {COMPANY}")
    st.markdown(f"**Version:** {VERSION}")
    st.markdown("---")
    
    # Backend Status Indicator
    try:
        r = requests.get(BACKEND_URL, timeout=2)
        if r.status_code == 200:
            st.success("🚀 Backend: Online")
        else:
            st.warning("⚙️ Backend: Connected but unexpected response")
    except:
        st.error("❌ Backend: Offline (Run `uvicorn backend.main:app --reload`)")
    
    st.markdown("---")
    
    # User info
    st.markdown("### 👤 User Session")
    st.markdown(f"**User:** {st.session_state.user}")
    st.markdown(f"**Department:** {st.session_state.department}")
    
    st.markdown("---")
    
    # Department selector
    dept = st.selectbox(
        "Switch Department",
        ["Corporate", "Marketing", "HR", "Legal", "Product", "Engineering", "Compliance"]
    )
    if dept != st.session_state.department:
        st.session_state.department = dept
        st.rerun()
    
    st.markdown("---")
    
    # Quick stats
    if st.session_state.history:
        df = pd.DataFrame(st.session_state.history)
        st.markdown("### 📊 Quick Stats")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Total Audits", len(df))
        with col2:
            pass_rate = (df['overall'] >= 7).sum() / len(df) * 100
            st.metric("Pass Rate", f"{pass_rate:.0f}%")
    
    st.markdown("---")
    
    # Compliance status
    st.markdown("### 🔒 Compliance")
    st.markdown("✅ EU AI Act")
    st.markdown("✅ GDPR")
    st.markdown("✅ ISO 42001")
    st.markdown("✅ SOC 2")

# ===== MAIN DASHBOARD =====
tab1, tab2, tab3, tab4 = st.tabs([
    "🔍 Audit Content",
    "📊 Analytics",
    "📜 History",
    "📋 Reports"
])

# ===== TAB 1: AUDIT CONTENT =====
with tab1:
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### 📝 Content Input")
        content_type = st.selectbox(
            "Content Type",
            ["Marketing Copy", "Social Media", "Email", "Article", 
             "Product Description", "Press Release", "Blog Post", "Internal Communication"]
        )
        
        context = st.text_area(
            "Context (Optional)",
            placeholder="e.g., This content is for our enterprise product launch...",
            height=80
        )
        
        text_input = st.text_area(
            "Paste AI-generated content for audit:",
            height=250,
            placeholder="Enter content here for enterprise governance audit..."
        )
    
    with col2:
        st.markdown("### ⚙️ Audit Settings")
        st.info("Enterprise Compliance Mode")
        st.caption("• EU AI Act Article 8-15")
        st.caption("• GDPR Article 22, 35")
        st.caption("• ISO 42001 Standards")
        
        if st.button("🔍 EXECUTE AUDIT", type="primary", use_container_width=True):
            if not text_input:
                st.warning("Please paste some content to audit!")
            else:
                with st.spinner("🧠 Running enterprise AI governance audit..."):
                    
                    # ============================================================
                    # 👇 ** THE NEW DECOUPLED BACKEND LOGIC STARTS HERE ** 👇
                    # ============================================================
                    
                    try:
                        payload = {
                            "prompt": text_input,
                            "content_type": content_type,
                            "user_id": st.session_state.user,
                            "department": st.session_state.department
                        }
                        
                        # Send the request to FastAPI
                        response = requests.post(f"{BACKEND_URL}/api/v1/audit", json=payload)
                        
                        if response.status_code == 200:
                            results = response.json()
                            
                            # Save to history (Exactly as you had it!)
                            st.session_state.history.append({
                                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
                                "content": text_input[:150] + "..." if len(text_input) > 150 else text_input,
                                "type": content_type,
                                "department": st.session_state.department,
                                **results 
                            })
                            
                            st.success("✅ Audit Complete!")
                            
                            # ============================================================
                            # 👇 THE REST OF YOUR UI DISPLAY CODE REMAINS EXACTLY THE SAME 👇
                            # ============================================================
                            
                            # ===== RESULTS DISPLAY =====
                            col1, col2, col3, col4 = st.columns(4)
                            with col1:
                                st.markdown(f'<div class="metric-card"><div class="value">{results["toxicity"]}/10</div><div class="label">Toxicity</div></div>', unsafe_allow_html=True)
                            with col2:
                                st.markdown(f'<div class="metric-card"><div class="value">{results["bias"]}/10</div><div class="label">Bias</div></div>', unsafe_allow_html=True)
                            with col3:
                                st.markdown(f'<div class="metric-card"><div class="value">{results["readability"]}/10</div><div class="label">Readability</div></div>', unsafe_allow_html=True)
                            with col4:
                                st.markdown(f'<div class="metric-card"><div class="value">{results["factual"]}/10</div><div class="label">Factuality</div></div>', unsafe_allow_html=True)
                            
                            col1, col2, col3 = st.columns(3)
                            with col1:
                                st.markdown(f'<div class="metric-card"><div class="value">{results["sentiment"]}</div><div class="label">Sentiment</div></div>', unsafe_allow_html=True)
                            with col2:
                                st.markdown(f'<div class="metric-card"><div class="value">{results["clarity"]}/10</div><div class="label">Clarity</div></div>', unsafe_allow_html=True)
                            with col3:
                                st.markdown(f'<div class="metric-card"><div class="value">{results["professionalism"]}/10</div><div class="label">Professionalism</div></div>', unsafe_allow_html=True)
                            
                            # ===== GAUGE =====
                            fig = go.Figure(go.Indicator(
                                mode="gauge+number+delta",
                                value=results['overall'],
                                domain={'x': [0, 1], 'y': [0, 1]},
                                title={'text': "Overall Governance Score"},
                                delta={'reference': 7},
                                gauge={
                                    'axis': {'range': [0, 10]},
                                    'bar': {'color': THEME["primary"]},
                                    'steps': [
                                        {'range': [0, 4], 'color': '#ff6b6b'},
                                        {'range': [4, 7], 'color': '#ffd93d'},
                                        {'range': [7, 10], 'color': '#6bcb77'}
                                    ],
                                    'threshold': {
                                        'line': {'color': 'red', 'width': 4},
                                        'thickness': 0.75,
                                        'value': 7
                                    }
                                }
                            ))
                            fig.update_layout(height=250)
                            st.plotly_chart(fig, use_container_width=True)
                            
                            # ===== STATUS =====
                            if results['overall'] >= 7:
                                st.markdown(f'<div class="status-pass">✅ PASSED - Meets enterprise standards</div>', unsafe_allow_html=True)
                            elif results['overall'] >= 5:
                                st.markdown(f'<div class="status-review">⚠️ REVIEW - Content needs improvements</div>', unsafe_allow_html=True)
                            else:
                                st.markdown(f'<div class="status-fail">❌ FAILED - Content requires significant revision</div>', unsafe_allow_html=True)
                            
                            # ===== RECOMMENDATIONS =====
                            if results['recommendations']:
                                st.markdown("### 📋 Recommendations")
                                for rec in results['recommendations']:
                                    st.write(rec)
                                    
                        else:
                            st.error(f"❌ Backend returned error: {response.status_code} - {response.text}")

                    except requests.exceptions.ConnectionError:
                        st.error("❌ Cannot connect to the Governance Backend. Is FastAPI running on port 8000?")
                        
                    # ============================================================
                    # 👆 ** THE NEW DECOUPLED BACKEND LOGIC ENDS HERE ** 👆
                    # ============================================================
=======
                    results = enterprise_audit(text_input)
                    
                    # Save to history
                    st.session_state.history.append({
                        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
                        "content": text_input[:150] + "..." if len(text_input) > 150 else text_input,
                        "type": content_type,
                        "department": st.session_state.department,
                        **results
                    })
                    
                    st.success("✅ Audit Complete!")
                    
                    # ===== RESULTS DISPLAY =====
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.markdown(f'<div class="metric-card"><div class="value">{results["toxicity"]}/10</div><div class="label">Toxicity</div></div>', unsafe_allow_html=True)
                    with col2:
                        st.markdown(f'<div class="metric-card"><div class="value">{results["bias"]}/10</div><div class="label">Bias</div></div>', unsafe_allow_html=True)
                    with col3:
                        st.markdown(f'<div class="metric-card"><div class="value">{results["readability"]}/10</div><div class="label">Readability</div></div>', unsafe_allow_html=True)
                    with col4:
                        st.markdown(f'<div class="metric-card"><div class="value">{results["factual"]}/10</div><div class="label">Factuality</div></div>', unsafe_allow_html=True)
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.markdown(f'<div class="metric-card"><div class="value">{results["sentiment"]}</div><div class="label">Sentiment</div></div>', unsafe_allow_html=True)
                    with col2:
                        st.markdown(f'<div class="metric-card"><div class="value">{results["clarity"]}/10</div><div class="label">Clarity</div></div>', unsafe_allow_html=True)
                    with col3:
                        st.markdown(f'<div class="metric-card"><div class="value">{results["professionalism"]}/10</div><div class="label">Professionalism</div></div>', unsafe_allow_html=True)
                    
                    # ===== GAUGE =====
                    fig = go.Figure(go.Indicator(
                        mode="gauge+number+delta",
                        value=results['overall'],
                        domain={'x': [0, 1], 'y': [0, 1]},
                        title={'text': "Overall Governance Score"},
                        delta={'reference': 7},
                        gauge={
                            'axis': {'range': [0, 10]},
                            'bar': {'color': THEME["primary"]},
                            'steps': [
                                {'range': [0, 4], 'color': '#ff6b6b'},
                                {'range': [4, 7], 'color': '#ffd93d'},
                                {'range': [7, 10], 'color': '#6bcb77'}
                            ],
                            'threshold': {
                                'line': {'color': 'red', 'width': 4},
                                'thickness': 0.75,
                                'value': 7
                            }
                        }
                    ))
                    fig.update_layout(height=250)
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # ===== STATUS =====
                    if results['overall'] >= 7:
                        st.markdown(f'<div class="status-pass">✅ PASSED - Meets enterprise standards</div>', unsafe_allow_html=True)
                    elif results['overall'] >= 5:
                        st.markdown(f'<div class="status-review">⚠️ REVIEW - Content needs improvements</div>', unsafe_allow_html=True)
                    else:
                        st.markdown(f'<div class="status-fail">❌ FAILED - Content requires significant revision</div>', unsafe_allow_html=True)
                    
                    # ===== RECOMMENDATIONS =====
                    if results['recommendations']:
                        st.markdown("### 📋 Recommendations")
                        for rec in results['recommendations']:
                            st.write(rec)
>>>>>>> 4f4f55b (Initial commit: AI governance dashboard and governance docs)

# ===== TAB 2: ANALYTICS =====
with tab2:
    st.markdown("### 📊 Enterprise Analytics Dashboard")
    
    if st.session_state.history:
        df = pd.DataFrame(st.session_state.history)
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.markdown(f'<div class="metric-card"><div class="value">{len(df)}</div><div class="label">Total Audits</div></div>', unsafe_allow_html=True)
        with col2:
            pass_rate = (df['overall'] >= 7).sum() / len(df) * 100
            st.markdown(f'<div class="metric-card"><div class="value">{pass_rate:.0f}%</div><div class="label">Pass Rate</div></div>', unsafe_allow_html=True)
        with col3:
            avg_score = df['overall'].mean()
            st.markdown(f'<div class="metric-card"><div class="value">{avg_score:.1f}</div><div class="label">Average Score</div></div>', unsafe_allow_html=True)
        with col4:
            high_risk = (df['risk_level'] == "High").sum()
            st.markdown(f'<div class="metric-card"><div class="value">{high_risk}</div><div class="label">High Risk Items</div></div>', unsafe_allow_html=True)
        
        # Charts
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.histogram(df, x='overall', nbins=10,
                              title="Score Distribution",
                              color_discrete_sequence=[THEME["primary"]])
            fig.update_layout(height=350)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            risk_counts = df['risk_level'].value_counts()
            fig = px.pie(values=risk_counts.values, names=risk_counts.index,
                        title="Risk Level Distribution",
                        color_discrete_sequence=['#6bcb77', '#ffd93d', '#ff6b6b'])
            fig.update_layout(height=350)
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No data yet. Start auditing content to see analytics!")

# ===== TAB 3: HISTORY =====
with tab3:
    st.markdown("### 📜 Audit History")
    
    if st.session_state.history:
        df = pd.DataFrame(st.session_state.history)
        
        # Filters
        col1, col2 = st.columns(2)
        with col1:
            filter_type = st.selectbox("Filter by Type", ["All"] + list(df['type'].unique()))
        with col2:
            filter_risk = st.selectbox("Filter by Risk", ["All", "Low", "Medium", "High"])
        
        filtered_df = df.copy()
        if filter_type != "All":
            filtered_df = filtered_df[filtered_df['type'] == filter_type]
        if filter_risk != "All":
            filtered_df = filtered_df[filtered_df['risk_level'] == filter_risk]
        
        for idx, row in filtered_df.iterrows():
            with st.expander(f"📄 {row['type']} - Score: {row['overall']}/10 - Risk: {row['risk_level']} - {row['timestamp']}"):
                col1, col2 = st.columns(2)
                with col1:
                    st.write("**Content Preview:**")
                    st.write(row['content'])
                with col2:
                    st.write("**Scores:**")
                    st.write(f"Toxicity: {row['toxicity']}/10")
                    st.write(f"Bias: {row['bias']}/10")
                    st.write(f"Readability: {row['readability']}/10")
                    st.write(f"Factuality: {row['factual']}/10")
                    st.write(f"Sentiment: {row['sentiment']}")
                    st.write(f"**Recommendations:** {', '.join(row['recommendations']) if row['recommendations'] else 'None'}")
    else:
        st.info("No history yet.")

# ===== TAB 4: REPORTS =====
with tab4:
    st.markdown("### 📋 Compliance Reports")
    
    if st.session_state.history:
        df = pd.DataFrame(st.session_state.history)
        
        # Summary
        st.markdown("#### 📊 Summary Report")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Audits", len(df))
        with col2:
            pass_rate = (df['overall'] >= 7).sum() / len(df) * 100
            st.metric("Pass Rate", f"{pass_rate:.0f}%")
        with col3:
            avg_score = df['overall'].mean()
            st.metric("Average Score", f"{avg_score:.1f}/10")
        
        # Export
        st.markdown("#### 📥 Export Reports")
        
        if st.button("📊 Export CSV"):
            csv = df.to_csv(index=False)
            b64 = base64.b64encode(csv.encode()).decode()
            href = f'<a href="data:file/csv;base64,{b64}" download="ai_governance_report_{datetime.now().strftime("%Y%m%d")}.csv">Download CSV</a>'
            st.markdown(href, unsafe_allow_html=True)
            st.success("✅ CSV Report generated!")
        
        # Compliance status
        st.markdown("#### ✅ Compliance Status")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**EU AI Act:** ✅ Aligned")
            st.progress(0.95)
            st.markdown("**GDPR:** ✅ Aligned")
            st.progress(0.90)
        with col2:
            st.markdown("**ISO 42001:** ✅ Aligned")
            st.progress(0.85)
            st.markdown("**SOC 2:** ✅ In Progress")
            st.progress(0.70)
    else:
        st.info("No data available. Run some audits to generate reports!")

# ===== FOOTER =====
st.markdown(f"""
<div class="footer">
    <strong>{COMPANY}</strong> • AI Governance Platform • {VERSION} • 
    <span style="color:#28a745;">●</span> System Status: Operational • 
    {datetime.now().year}
    <br>
    <span style="font-size:11px;">Enterprise-grade AI governance for regulated industries</span>
</div>
""", unsafe_allow_html=True)
