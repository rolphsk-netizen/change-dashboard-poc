import streamlit as st
import pandas as pd
import plotly.express as px

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="Change Management Dashboard", layout="wide")
st.title("Change Management Dashboard: Proof of Concept")

# --- SESSION STATE INITIALIZATION (IN-MEMORY DATA) ---
# This ensures data persists while the app is running

if 'stakeholder_data' not in st.session_state:
    st.session_state.stakeholder_data = pd.DataFrame({
        'Stakeholder_Group_Name': ['SysAdmins'], 'Department': ['IT'], 'Role_Level': ['Staff'],
        'Headcount': [15], 'Influence_Score': [8], 'Support_Score': [4], 'Engagement_Score': [5],
        'Primary_Concern': ['Workload'], 'Last_Touchpoint_Date': ['2026-12-01'], 'Intervention_Required': ['Yes']
    })

if 'comms_data' not in st.session_state:
    st.session_state.comms_data = pd.DataFrame({
        'Department': ['IT'], 'Email_Open_Rate': [85], 'Town_Hall_Attendance': [60]
    })

if 'training_data' not in st.session_state:
    st.session_state.training_data = pd.DataFrame({
        'Department': ['IT'], 'Completed': [45], 'Pending': [10]
    })

if 'adoption_data' not in st.session_state:
    st.session_state.adoption_data = pd.DataFrame({
        'Week': ['Week 1'], 'System_Logins': [120], 'Helpdesk_Tickets': [50]
    })

if 'milestone_data' not in st.session_state:
    st.session_state.milestone_data = pd.DataFrame({
        'Milestone': ['Project Kickoff'], 'Target_Date': ['2026-10-01'],
        'Status': ['Complete'], 'Health_RAG': ['Green']
    })

# --- DASHBOARD LAYOUT (TABS) ---
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "1. Stakeholder Engagement",
    "2. Communications",
    "3. Training & Capability",
    "4. Readiness & Adoption",
    "5. Project Health"
])

# --- TAB 1: STAKEHOLDER ENGAGEMENT ---
with tab1:
    st.header("Stakeholder Engagement Matrix")

    with st.expander("➕ Add New Stakeholder Group"):
        with st.form("stakeholder_form", clear_on_submit=True):
            col1, col2 = st.columns(2)
            with col1:
                sh_group = st.text_input("Stakeholder Group Name")
                sh_dept = st.text_input("Department")
                sh_role = st.text_input("Role Level")
                sh_headcount = st.number_input("Headcount", min_value=1, step=1)
                sh_date = st.date_input("Last Touchpoint Date")
            with col2:
                sh_inf = st.slider("Influence Score (1-10)", 1, 10, 5)
                sh_sup = st.slider("Support Score (1-10)", 1, 10, 5)
                sh_eng = st.slider("Engagement Score (1-10)", 1, 10, 5)
                sh_concern = st.text_input("Primary Concern")
                sh_interv = st.selectbox("Intervention Required?", ["No", "Yes"])

            if st.form_submit_button("Add Stakeholder"):
                new_row = pd.DataFrame([{
                    'Stakeholder_Group_Name': sh_group, 'Department': sh_dept, 'Role_Level': sh_role,
                    'Headcount': sh_headcount, 'Influence_Score': sh_inf, 'Support_Score': sh_sup,
                    'Engagement_Score': sh_eng, 'Primary_Concern': sh_concern,
                    'Last_Touchpoint_Date': str(sh_date), 'Intervention_Required': sh_interv
                }])
                st.session_state.stakeholder_data = pd.concat([st.session_state.stakeholder_data, new_row],
                                                              ignore_index=True)
                st.rerun()

    departments = st.session_state.stakeholder_data['Department'].unique()
    selected_deps = st.multiselect("Filter by Department (Stakeholders)", departments, default=departments)
    filtered_stakeholders = st.session_state.stakeholder_data[
        st.session_state.stakeholder_data['Department'].isin(selected_deps)]

    if not filtered_stakeholders.empty:
        fig1 = px.scatter(
            filtered_stakeholders, x='Support_Score', y='Influence_Score', size='Headcount',
            color='Department', hover_name='Stakeholder_Group_Name',
            hover_data=['Role_Level', 'Primary_Concern', 'Intervention_Required', 'Last_Touchpoint_Date'],
            range_x=[0, 10], range_y=[0, 10]
        )
        fig1.add_hline(y=5, line_dash="dash", line_color="gray")
        fig1.add_vline(x=5, line_dash="dash", line_color="gray")
        st.plotly_chart(fig1, use_container_width=True)

    st.dataframe(filtered_stakeholders, use_container_width=True, hide_index=True)

# --- TAB 2: COMMUNICATIONS ---
with tab2:
    st.header("Communications Effectiveness")

    with st.expander("➕ Add Communications Data"):
        with st.form("comms_form", clear_on_submit=True):
            c_dept = st.text_input("Department (Comms)")
            c_email = st.number_input("Email Open Rate (%)", min_value=0, max_value=100, step=1)
            c_townhall = st.number_input("Town Hall Attendance (%)", min_value=0, max_value=100, step=1)

            if st.form_submit_button("Add Data"):
                new_row = pd.DataFrame(
                    [{'Department': c_dept, 'Email_Open_Rate': c_email, 'Town_Hall_Attendance': c_townhall}])
                st.session_state.comms_data = pd.concat([st.session_state.comms_data, new_row], ignore_index=True)
                st.rerun()

    if not st.session_state.comms_data.empty:
        fig2 = px.bar(
            st.session_state.comms_data, x='Department', y=['Email_Open_Rate', 'Town_Hall_Attendance'],
            barmode='group', title="Engagement Metrics by Department"
        )
        st.plotly_chart(fig2, use_container_width=True)

# --- TAB 3: TRAINING & CAPABILITY ---
with tab3:
    st.header("Training & Capability Development")

    with st.expander("➕ Add Training Data"):
        with st.form("training_form", clear_on_submit=True):
            t_dept = st.text_input("Department (Training)")
            t_comp = st.number_input("Completed", min_value=0, step=1)
            t_pend = st.number_input("Pending", min_value=0, step=1)

            if st.form_submit_button("Add Data"):
                new_row = pd.DataFrame([{'Department': t_dept, 'Completed': t_comp, 'Pending': t_pend}])
                st.session_state.training_data = pd.concat([st.session_state.training_data, new_row], ignore_index=True)
                st.rerun()

    t_data = st.session_state.training_data.copy()
    if not t_data.empty:
        t_data['Completion_Rate'] = (t_data['Completed'] / (t_data['Completed'] + t_data['Pending'])) * 100
        t_data['Completion_Rate'] = t_data['Completion_Rate'].fillna(0)  # Handle division by zero

        fig3 = px.bar(
            t_data, x='Completion_Rate', y='Department', orientation='h',
            title="Training Completion Rate by Department",
            color='Completion_Rate', color_continuous_scale='RdYlGn', range_x=[0, 100]
        )
        st.plotly_chart(fig3, use_container_width=True)

# --- TAB 4: READINESS & ADOPTION ---
with tab4:
    st.header("Readiness & Adoption Trends")

    with st.expander("➕ Add Adoption Data"):
        with st.form("adoption_form", clear_on_submit=True):
            a_week = st.text_input("Week (e.g., Week 2)")
            a_logins = st.number_input("System Logins", min_value=0, step=1)
            a_tickets = st.number_input("Helpdesk Tickets", min_value=0, step=1)

            if st.form_submit_button("Add Data"):
                new_row = pd.DataFrame([{'Week': a_week, 'System_Logins': a_logins, 'Helpdesk_Tickets': a_tickets}])
                st.session_state.adoption_data = pd.concat([st.session_state.adoption_data, new_row], ignore_index=True)
                st.rerun()

    if not st.session_state.adoption_data.empty:
        fig4 = px.line(
            st.session_state.adoption_data, x='Week', y=['System_Logins', 'Helpdesk_Tickets'],
            markers=True, title="System Usage vs. Helpdesk Tickets"
        )
        st.plotly_chart(fig4, use_container_width=True)

# --- TAB 5: PROJECT HEALTH ---
with tab5:
    st.header("Overall Project Health & Milestones")

    with st.expander("➕ Add Milestone"):
        with st.form("milestone_form", clear_on_submit=True):
            m_name = st.text_input("Milestone Name")
            m_date = st.date_input("Target Date")
            m_status = st.selectbox("Status", ["Not Started", "In Progress", "Complete"])
            m_rag = st.selectbox("Health (RAG)", ["Green", "Amber", "Red"])

            if st.form_submit_button("Add Milestone"):
                new_row = pd.DataFrame(
                    [{'Milestone': m_name, 'Target_Date': str(m_date), 'Status': m_status, 'Health_RAG': m_rag}])
                st.session_state.milestone_data = pd.concat([st.session_state.milestone_data, new_row],
                                                            ignore_index=True)
                st.rerun()

    st.dataframe(st.session_state.milestone_data, use_container_width=True, hide_index=True)