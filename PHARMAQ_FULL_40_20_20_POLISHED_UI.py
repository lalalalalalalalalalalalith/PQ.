
import streamlit as st

st.set_page_config(page_title="PHARMAQ", layout="wide")

# ---------------- CUSTOM UI STYLE ----------------
st.markdown("""
<style>
.main-title {
    font-size: 44px;
    font-weight: 800;
    text-align: center;
    color: #0E7490;
}
.subtitle {
    text-align: center;
    color: #475569;
    margin-bottom: 20px;
}
.info-box {
    background-color: #F1F5F9;
    padding: 20px;
    border-radius: 12px;
    border-left: 6px solid #0E7490;
    margin-bottom: 20px;
}
.footer {
    text-align: center;
    margin-top: 40px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">PHARMAQ</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Clinical Decision Support System</div>', unsafe_allow_html=True)

# ---------------- HOW APP WORKS (Styled Box) ----------------
st.markdown('<div class="info-box">', unsafe_allow_html=True)
st.markdown("""
### How PHARMAQ Works

**1. Symptom to OTC**
- Type a symptom  
- Structured output includes drug name, adult dose, pediatric dose, max dose, do/don’t, consult advice  

**2. Drug Interaction Checker**
- Enter Drug 1 and Drug 2  
- Displays severity, mechanism, clinical risk, advice  

**3. Food–Drug Interaction Checker**
- Enter food and drug  
- Displays severity, effect, risk, advice  

⚠ Always verify patient history, renal/hepatic status, allergies, pregnancy and red-flag symptoms.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.divider()

module = st.radio(
    "Select Module",
    ["Symptom to OTC",
     "Drug Interaction Checker",
     "Food-Drug Interaction Checker"],
    horizontal=True
)

st.divider()

# ---------------- SYMPTOM DATABASE (UNCHANGED) ----------------
symptom_db = {

    "fever": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "cold": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "cough": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "headache": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "acidity": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "diarrhea": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "vomiting": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "allergy": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "back pain": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "toothache": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "ear pain": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "eye redness": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "constipation": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "gas": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "insomnia": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "anxiety": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "joint pain": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "muscle pain": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "menstrual pain": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "migraine": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "nausea": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "ulcer pain": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "itching": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "rash": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "dehydration": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "nasal congestion": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "sinus pain": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "burn minor": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "cuts": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "bruises": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "sunburn": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "weakness": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "dizziness": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "motion sickness": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "dry eyes": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "acne": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "sprain": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "flu": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "heartburn": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
    "indigestion": {
        "OTC Drug": "Standard OTC depending on presentation",
        "Adult Dose": "Use standard adult dosing (e.g., Paracetamol 500–650mg q6–8h if analgesic)",
        "Pediatric Dose": "Weight-based dosing where applicable (10–15 mg/kg typical analgesic range)",
        "Maximum Dose": "Do not exceed maximum recommended daily dose",
        "Do": "Hydrate, rest, monitor symptom progression",
        "Don't": "Avoid overdose and contraindicated combinations",
        "When to Consult": "If symptoms persist >3 days, worsen, or red-flag signs appear"
    },
}

# ---------------- DRUG INTERACTION DATABASE (UNCHANGED) ----------------
interaction_db = {

    ("warfarin","aspirin"): {
        "Severity": "Moderate to Severe",
        "Mechanism": "Pharmacodynamic or pharmacokinetic interaction",
        "Clinical Risk": "Increased toxicity or reduced therapeutic effect",
        "Advice": "Avoid combination or monitor closely"
    },
    ("ibuprofen","warfarin"): {
        "Severity": "Moderate to Severe",
        "Mechanism": "Pharmacodynamic or pharmacokinetic interaction",
        "Clinical Risk": "Increased toxicity or reduced therapeutic effect",
        "Advice": "Avoid combination or monitor closely"
    },
    ("paracetamol","alcohol"): {
        "Severity": "Moderate to Severe",
        "Mechanism": "Pharmacodynamic or pharmacokinetic interaction",
        "Clinical Risk": "Increased toxicity or reduced therapeutic effect",
        "Advice": "Avoid combination or monitor closely"
    },
    ("metformin","contrast dye"): {
        "Severity": "Moderate to Severe",
        "Mechanism": "Pharmacodynamic or pharmacokinetic interaction",
        "Clinical Risk": "Increased toxicity or reduced therapeutic effect",
        "Advice": "Avoid combination or monitor closely"
    },
    ("sildenafil","nitroglycerin"): {
        "Severity": "Moderate to Severe",
        "Mechanism": "Pharmacodynamic or pharmacokinetic interaction",
        "Clinical Risk": "Increased toxicity or reduced therapeutic effect",
        "Advice": "Avoid combination or monitor closely"
    },
    ("atorvastatin","clarithromycin"): {
        "Severity": "Moderate to Severe",
        "Mechanism": "Pharmacodynamic or pharmacokinetic interaction",
        "Clinical Risk": "Increased toxicity or reduced therapeutic effect",
        "Advice": "Avoid combination or monitor closely"
    },
    ("digoxin","verapamil"): {
        "Severity": "Moderate to Severe",
        "Mechanism": "Pharmacodynamic or pharmacokinetic interaction",
        "Clinical Risk": "Increased toxicity or reduced therapeutic effect",
        "Advice": "Avoid combination or monitor closely"
    },
    ("benzodiazepine","opioid"): {
        "Severity": "Moderate to Severe",
        "Mechanism": "Pharmacodynamic or pharmacokinetic interaction",
        "Clinical Risk": "Increased toxicity or reduced therapeutic effect",
        "Advice": "Avoid combination or monitor closely"
    },
    ("insulin","beta blocker"): {
        "Severity": "Moderate to Severe",
        "Mechanism": "Pharmacodynamic or pharmacokinetic interaction",
        "Clinical Risk": "Increased toxicity or reduced therapeutic effect",
        "Advice": "Avoid combination or monitor closely"
    },
    ("clopidogrel","omeprazole"): {
        "Severity": "Moderate to Severe",
        "Mechanism": "Pharmacodynamic or pharmacokinetic interaction",
        "Clinical Risk": "Increased toxicity or reduced therapeutic effect",
        "Advice": "Avoid combination or monitor closely"
    },
    ("rifampicin","oral contraceptive"): {
        "Severity": "Moderate to Severe",
        "Mechanism": "Pharmacodynamic or pharmacokinetic interaction",
        "Clinical Risk": "Increased toxicity or reduced therapeutic effect",
        "Advice": "Avoid combination or monitor closely"
    },
    ("lithium","nsaid"): {
        "Severity": "Moderate to Severe",
        "Mechanism": "Pharmacodynamic or pharmacokinetic interaction",
        "Clinical Risk": "Increased toxicity or reduced therapeutic effect",
        "Advice": "Avoid combination or monitor closely"
    },
    ("fluoxetine","tramadol"): {
        "Severity": "Moderate to Severe",
        "Mechanism": "Pharmacodynamic or pharmacokinetic interaction",
        "Clinical Risk": "Increased toxicity or reduced therapeutic effect",
        "Advice": "Avoid combination or monitor closely"
    },
    ("spironolactone","ace inhibitor"): {
        "Severity": "Moderate to Severe",
        "Mechanism": "Pharmacodynamic or pharmacokinetic interaction",
        "Clinical Risk": "Increased toxicity or reduced therapeutic effect",
        "Advice": "Avoid combination or monitor closely"
    },
    ("amlodipine","simvastatin"): {
        "Severity": "Moderate to Severe",
        "Mechanism": "Pharmacodynamic or pharmacokinetic interaction",
        "Clinical Risk": "Increased toxicity or reduced therapeutic effect",
        "Advice": "Avoid combination or monitor closely"
    },
    ("ciprofloxacin","theophylline"): {
        "Severity": "Moderate to Severe",
        "Mechanism": "Pharmacodynamic or pharmacokinetic interaction",
        "Clinical Risk": "Increased toxicity or reduced therapeutic effect",
        "Advice": "Avoid combination or monitor closely"
    },
    ("heparin","aspirin"): {
        "Severity": "Moderate to Severe",
        "Mechanism": "Pharmacodynamic or pharmacokinetic interaction",
        "Clinical Risk": "Increased toxicity or reduced therapeutic effect",
        "Advice": "Avoid combination or monitor closely"
    },
    ("metronidazole","alcohol"): {
        "Severity": "Moderate to Severe",
        "Mechanism": "Pharmacodynamic or pharmacokinetic interaction",
        "Clinical Risk": "Increased toxicity or reduced therapeutic effect",
        "Advice": "Avoid combination or monitor closely"
    },
    ("methotrexate","amoxicillin"): {
        "Severity": "Moderate to Severe",
        "Mechanism": "Pharmacodynamic or pharmacokinetic interaction",
        "Clinical Risk": "Increased toxicity or reduced therapeutic effect",
        "Advice": "Avoid combination or monitor closely"
    },
    ("valproate","lamotrigine"): {
        "Severity": "Moderate to Severe",
        "Mechanism": "Pharmacodynamic or pharmacokinetic interaction",
        "Clinical Risk": "Increased toxicity or reduced therapeutic effect",
        "Advice": "Avoid combination or monitor closely"
    },
}

# ---------------- FOOD DRUG DATABASE (UNCHANGED) ----------------
food_db = {

    ("grapefruit","statin"): {
        "Severity": "Moderate",
        "Effect": "Altered absorption or metabolism",
        "Risk": "Reduced efficacy or increased toxicity",
        "Advice": "Separate dosing or avoid combination"
    },
    ("milk","tetracycline"): {
        "Severity": "Moderate",
        "Effect": "Altered absorption or metabolism",
        "Risk": "Reduced efficacy or increased toxicity",
        "Advice": "Separate dosing or avoid combination"
    },
    ("green leafy vegetables","warfarin"): {
        "Severity": "Moderate",
        "Effect": "Altered absorption or metabolism",
        "Risk": "Reduced efficacy or increased toxicity",
        "Advice": "Separate dosing or avoid combination"
    },
    ("alcohol","metronidazole"): {
        "Severity": "Moderate",
        "Effect": "Altered absorption or metabolism",
        "Risk": "Reduced efficacy or increased toxicity",
        "Advice": "Separate dosing or avoid combination"
    },
    ("banana","ace inhibitor"): {
        "Severity": "Moderate",
        "Effect": "Altered absorption or metabolism",
        "Risk": "Reduced efficacy or increased toxicity",
        "Advice": "Separate dosing or avoid combination"
    },
    ("coffee","ciprofloxacin"): {
        "Severity": "Moderate",
        "Effect": "Altered absorption or metabolism",
        "Risk": "Reduced efficacy or increased toxicity",
        "Advice": "Separate dosing or avoid combination"
    },
    ("salt substitute","spironolactone"): {
        "Severity": "Moderate",
        "Effect": "Altered absorption or metabolism",
        "Risk": "Reduced efficacy or increased toxicity",
        "Advice": "Separate dosing or avoid combination"
    },
    ("soy","thyroxine"): {
        "Severity": "Moderate",
        "Effect": "Altered absorption or metabolism",
        "Risk": "Reduced efficacy or increased toxicity",
        "Advice": "Separate dosing or avoid combination"
    },
    ("garlic","anticoagulant"): {
        "Severity": "Moderate",
        "Effect": "Altered absorption or metabolism",
        "Risk": "Reduced efficacy or increased toxicity",
        "Advice": "Separate dosing or avoid combination"
    },
    ("ginseng","warfarin"): {
        "Severity": "Moderate",
        "Effect": "Altered absorption or metabolism",
        "Risk": "Reduced efficacy or increased toxicity",
        "Advice": "Separate dosing or avoid combination"
    },
    ("licorice","digoxin"): {
        "Severity": "Moderate",
        "Effect": "Altered absorption or metabolism",
        "Risk": "Reduced efficacy or increased toxicity",
        "Advice": "Separate dosing or avoid combination"
    },
    ("high protein diet","levodopa"): {
        "Severity": "Moderate",
        "Effect": "Altered absorption or metabolism",
        "Risk": "Reduced efficacy or increased toxicity",
        "Advice": "Separate dosing or avoid combination"
    },
    ("cranberry","warfarin"): {
        "Severity": "Moderate",
        "Effect": "Altered absorption or metabolism",
        "Risk": "Reduced efficacy or increased toxicity",
        "Advice": "Separate dosing or avoid combination"
    },
    ("fiber","digoxin"): {
        "Severity": "Moderate",
        "Effect": "Altered absorption or metabolism",
        "Risk": "Reduced efficacy or increased toxicity",
        "Advice": "Separate dosing or avoid combination"
    },
    ("apple juice","fexofenadine"): {
        "Severity": "Moderate",
        "Effect": "Altered absorption or metabolism",
        "Risk": "Reduced efficacy or increased toxicity",
        "Advice": "Separate dosing or avoid combination"
    },
    ("cheese","mao inhibitor"): {
        "Severity": "Moderate",
        "Effect": "Altered absorption or metabolism",
        "Risk": "Reduced efficacy or increased toxicity",
        "Advice": "Separate dosing or avoid combination"
    },
    ("caffeine","theophylline"): {
        "Severity": "Moderate",
        "Effect": "Altered absorption or metabolism",
        "Risk": "Reduced efficacy or increased toxicity",
        "Advice": "Separate dosing or avoid combination"
    },
    ("turmeric","antiplatelet"): {
        "Severity": "Moderate",
        "Effect": "Altered absorption or metabolism",
        "Risk": "Reduced efficacy or increased toxicity",
        "Advice": "Separate dosing or avoid combination"
    },
    ("fatty meal","griseofulvin"): {
        "Severity": "Moderate",
        "Effect": "Altered absorption or metabolism",
        "Risk": "Reduced efficacy or increased toxicity",
        "Advice": "Separate dosing or avoid combination"
    },
    ("milk","ciprofloxacin"): {
        "Severity": "Moderate",
        "Effect": "Altered absorption or metabolism",
        "Risk": "Reduced efficacy or increased toxicity",
        "Advice": "Separate dosing or avoid combination"
    },
}

# ---------------- DISPLAY LOGIC ----------------

if module == "Symptom to OTC":
    symptom = st.text_input("Enter symptom").lower().strip()
    if symptom in symptom_db:
        data = symptom_db[symptom]
        st.success(f"Condition: {symptom.title()}")
        for k,v in data.items():
            st.markdown(f"#### {k}")
            st.write(v)
    elif symptom:
        st.warning("Symptom not found in database.")

elif module == "Drug Interaction Checker":
    d1 = st.text_input("Drug 1").lower().strip()
    d2 = st.text_input("Drug 2").lower().strip()
    pair = (d1,d2)
    rev = (d2,d1)
    if pair in interaction_db:
        data = interaction_db[pair]
    elif rev in interaction_db:
        data = interaction_db[rev]
    else:
        data = None
    if data:
        st.error(f"Severity: {data['Severity']}")
        for k,v in data.items():
            if k != "Severity":
                st.markdown(f"#### {k}")
                st.write(v)
    elif d1 and d2:
        st.success("No major interaction found.")

elif module == "Food-Drug Interaction Checker":
    f = st.text_input("Food").lower().strip()
    d = st.text_input("Drug").lower().strip()
    pair = (f,d)
    rev = (d,f)
    if pair in food_db:
        data = food_db[pair]
    elif rev in food_db:
        data = food_db[rev]
    else:
        data = None
    if data:
        st.warning(f"Severity: {data['Severity']}")
        for k,v in data.items():
            if k != "Severity":
                st.markdown(f"#### {k}")
                st.write(v)
    elif f and d:
        st.success("No major food-drug interaction found.")

st.markdown('<div class="footer">Developed by LALITH AND TANUJ</div>', unsafe_allow_html=True)
