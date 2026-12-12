import streamlit as st
import plotly.graph_objects as go
from fuzzy_credit import build_system

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="FuzzyCredit",
    page_icon="🏦",
    layout="wide"
)

# ── Helper functions ──────────────────────────────────────────────────────────
def get_category(score):
    if score < 25:
        return "Very Low Risk", "#2ecc71"
    elif score < 45:
        return "Low Risk", "#3498db"
    elif score < 65:
        return "Medium Risk", "#f1c40f"
    elif score < 85:
        return "High Risk", "#e67e22"
    else:
        return "Very High Risk", "#e74c3c"

def make_gauge(score, color):
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        number={'suffix': "", 'font': {'size': 48}},
        gauge={
            'axis': {'range': [0, 100], 'tickwidth': 1},
            'bar': {'color': color, 'thickness': 0.3},
            'steps': [
                {'range': [0, 25],  'color': '#d5f5e3'},
                {'range': [25, 45], 'color': '#d6eaf8'},
                {'range': [45, 65], 'color': '#fef9e7'},
                {'range': [65, 85], 'color': '#fdebd0'},
                {'range': [85, 100],'color': '#fadbd8'},
            ],
            'threshold': {
                'line': {'color': color, 'width': 4},
                'thickness': 0.75,
                'value': score
            }
        }
    ))
    fig.update_layout(
        height=300,
        margin=dict(t=20, b=20, l=20, r=20),
        paper_bgcolor='rgba(0,0,0,0)',
        font={'color': 'white'}
    )
    return fig

# ── UI ────────────────────────────────────────────────────────────────────────
st.title("🏦 FuzzyCredit")
st.markdown("**Fuzzy Logic Based Credit Risk Assessment System** — Mamdani Inference Engine")
st.divider()

col_input, col_result = st.columns([1, 1], gap="large")

with col_input:
    st.subheader("📥 Applicant Profile")

    income    = st.slider("Income Stability",       0,    100,  70)
    debt      = st.slider("Debt to Income Ratio",   0.0,  1.0,  0.3, step=0.01)
    payment   = st.slider("Payment History",        0,    100,  75)
    employment= st.slider("Employment Years",       0,    40,   10)
    util      = st.slider("Credit Utilization",     0.0,  1.0,  0.3, step=0.01)
    assets    = st.slider("Assets Value",           0,    100,  60)

    calculate = st.button("Calculate Risk", type="primary", use_container_width=True)

with col_result:
    st.subheader("📊 Risk Assessment")

    if calculate:
        try:
            sim = build_system()
            sim.input['income_stability']   = income
            sim.input['debt_to_income']     = debt
            sim.input['payment_history']    = payment
            sim.input['employment_years']   = employment
            sim.input['credit_utilization'] = util
            sim.input['assets_value']       = assets
            sim.compute()

            score = sim.output['credit_risk']
            category, color = get_category(score)

            st.plotly_chart(make_gauge(score, color), use_container_width=True)
            st.markdown(
                f"<h2 style='text-align:center; color:{color};'>{category}</h2>",
                unsafe_allow_html=True
            )
            st.metric("Risk Score", f"{score:.1f} / 100")

        except KeyError:
            st.warning("⚠️ The selected input combination does not activate enough rules to produce an output. Please adjust the slider values.")
    else:
        st.info("👈 Set the applicant profile and click **Calculate Risk**.")