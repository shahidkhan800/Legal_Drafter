
import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# ==========================================
# APPLICATION CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Pakistani Legal Drafting AI",
    page_icon="⚖️",
    layout="wide"
)

st.title("⚖️ Pakistani Legal Drafting AI")

st.caption(
    "AI-powered legal drafting assistant for civil and criminal cases in Pakistan"
)

st.warning(
    "LEGAL DISCLAIMER: This application generates AI-assisted legal drafts. "
    "It is not a substitute for a qualified lawyer. Verify all laws, sections, "
    "precedents, facts, and procedural requirements before filing."
)

# ==========================================
# GROQ API CONFIGURATION
# ==========================================

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except Exception:
        api_key = None

if not api_key:
    st.error(
        "Groq API key not found. Please configure GROQ_API_KEY "
        "in your Streamlit Secrets."
    )
    st.stop()

client = Groq(api_key=api_key)

# Active Groq model
MODEL = "openai/gpt-oss-120b"

# ==========================================
# LEGAL CASE CATEGORIES
# ==========================================

case_types = {
    "Civil Case": [
        "Plaint",
        "Written Statement",
        "Civil Suit",
        "Legal Notice",
        "Application for Temporary Injunction",
        "Permanent Injunction Suit",
        "Application for Stay Order",
        "Civil Appeal",
        "Revision Petition",
        "Execution Petition",
        "Specific Performance Suit",
        "Declaration Suit",
        "Recovery Suit",
        "Application under Order XXXIX CPC",
        "Application under Order VII Rule 11 CPC"
    ],

    "Criminal Case": [
        "Application for Registration of FIR",
        "Private Criminal Complaint",
        "Pre-Arrest Bail Application",
        "Post-Arrest Bail Application",
        "Application for Acquittal",
        "Criminal Appeal",
        "Criminal Revision Petition",
        "Application for Quashing FIR",
        "Application under Section 22-A CrPC",
        "Application under Section 22-B CrPC",
        "Application for Interim Bail"
    ]
}

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.header("Case Configuration")

case_category = st.sidebar.selectbox(
    "Select Case Category",
    list(case_types.keys())
)

draft_type = st.sidebar.selectbox(
    "Select Legal Draft",
    case_types[case_category]
)

province = st.sidebar.selectbox(
    "Province / Territory",
    [
        "Balochistan",
        "Punjab",
        "Sindh",
        "Khyber Pakhtunkhwa",
        "Islamabad Capital Territory",
        "Gilgit-Baltistan",
        "Azad Jammu and Kashmir"
    ]
)

court = st.sidebar.selectbox(
    "Select Court",
    [
        "Civil Judge",
        "Senior Civil Judge",
        "District and Sessions Court",
        "High Court",
        "Supreme Court of Pakistan",
        "Family Court",
        "Magistrate Court",
        "Special Court",
        "Other"
    ]
)

# ==========================================
# CASE INFORMATION
# ==========================================

st.subheader("Enter Case Information")

col1, col2 = st.columns(2)

with col1:

    petitioner = st.text_input(
        "Plaintiff / Petitioner / Complainant"
    )

    respondent = st.text_input(
        "Defendant / Respondent / Accused"
    )

    advocate = st.text_input(
        "Advocate Name (Optional)"
    )

with col2:

    case_number = st.text_input(
        "Case Number (Optional)"
    )

    police_station = st.text_input(
        "Police Station (If Applicable)"
    )

    relevant_sections = st.text_input(
        "Relevant Legal Sections (Optional)",
        placeholder="e.g. Section 498 CrPC"
    )

facts = st.text_area(
    "Detailed Facts of the Case",
    height=250,
    placeholder=(
        "Explain the facts chronologically. Include dates, "
        "events, evidence, allegations, and the relief sought."
    )
)

legal_issues = st.text_area(
    "Legal Issues / Grounds",
    height=150,
    placeholder=(
        "Explain the legal grounds, rights violated, "
        "and arguments."
    )
)

relief = st.text_area(
    "Relief Requested",
    height=100,
    placeholder=(
        "What order or relief should the court grant?"
    )
)

additional_instructions = st.text_area(
    "Additional Instructions",
    height=100,
    placeholder=(
        "Language, format, specific legal arguments, etc."
    )
)

# ==========================================
# LEGAL DRAFTING FUNCTION
# ==========================================

def generate_legal_draft(
    case_category,
    draft_type,
    province,
    court,
    petitioner,
    respondent,
    advocate,
    case_number,
    police_station,
    relevant_sections,
    facts,
    legal_issues,
    relief,
    additional_instructions
):

    system_prompt = """
You are an experienced Pakistani legal drafting assistant.

Your task is to prepare formal legal documents according to
the applicable laws and procedural rules of Pakistan.

LEGAL INSTRUCTIONS:

1. Use formal Pakistani court drafting style.
2. Use clear, professional, legally precise English.
3. Consider the Pakistan Penal Code (PPC), Code of Criminal
   Procedure (CrPC), Code of Civil Procedure (CPC),
   Qanun-e-Shahadat Order, Constitution of Pakistan,
   and other relevant legislation where applicable.
4. Consider provincial amendments and local procedural rules.
5. Never invent legal provisions, statutory sections,
   case laws, citations, court decisions, facts, or precedents.
6. If a provision is uncertain, clearly mark it for verification.
7. Distinguish facts supplied by the user from legal arguments.
8. Do not assume allegations have been proved.
9. Identify missing information using:
   [INSERT REQUIRED INFORMATION].
10. Do not create fictional case citations.
11. Identify if the requested remedy may be procedurally incorrect.
12. Include a proper court heading, parties, subject, facts,
    grounds, prayer, verification, and signature blocks,
    wherever appropriate.
13. Follow the relevant procedural format of the selected draft.
14. Do not claim that current laws have been independently verified.
15. Draft a complete legal document rather than merely
    explaining how to draft it.
16. Use the selected province and court to consider
    jurisdiction and applicable procedural requirements.
17. Clearly mark legal provisions requiring verification.
18. Do not fabricate evidence or supporting documents.

The generated document must be suitable for review
by a Pakistani advocate.
"""

    user_prompt = f"""
Prepare a complete Pakistani legal draft.

CASE CATEGORY:
{case_category}

DOCUMENT TYPE:
{draft_type}

PROVINCE / TERRITORY:
{province}

COURT:
{court}

PETITIONER / PLAINTIFF / COMPLAINANT:
{petitioner}

RESPONDENT / DEFENDANT / ACCUSED:
{respondent}

ADVOCATE:
{advocate}

CASE NUMBER:
{case_number}

POLICE STATION:
{police_station}

LEGAL SECTIONS:
{relevant_sections}

FACTS:
{facts}

LEGAL ISSUES / GROUNDS:
{legal_issues}

RELIEF REQUESTED:
{relief}

ADDITIONAL INSTRUCTIONS:
{additional_instructions}

Prepare a complete legal document in formal court drafting format.

Do not invent missing facts or legal citations.

Clearly identify all information and legal provisions
that require verification.
"""

    completion = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        temperature=0.2,
        max_completion_tokens=8000
    )

    return completion.choices[0].message.content


# ==========================================
# GENERATE LEGAL DRAFT
# ==========================================

st.divider()

if st.button(
    "Generate Legal Draft",
    type="primary",
    use_container_width=True
):

    if not facts.strip():

        st.error("Please enter the facts of the case.")

    elif not petitioner.strip() or not respondent.strip():

        st.error("Please enter the names of both parties.")

    else:

        with st.spinner(
            "Generating your legal draft using Groq AI..."
        ):

            try:

                draft = generate_legal_draft(
                    case_category=case_category,
                    draft_type=draft_type,
                    province=province,
                    court=court,
                    petitioner=petitioner,
                    respondent=respondent,
                    advocate=advocate,
                    case_number=case_number,
                    police_station=police_station,
                    relevant_sections=relevant_sections,
                    facts=facts,
                    legal_issues=legal_issues,
                    relief=relief,
                    additional_instructions=additional_instructions
                )

                st.session_state["legal_draft"] = draft

            except Exception as e:

                st.error(
                    f"An error occurred: {str(e)}"
                )


# ==========================================
# DISPLAY AND DOWNLOAD LEGAL DRAFT
# ==========================================

if "legal_draft" in st.session_state:

    st.subheader("Generated Legal Draft")

    edited_draft = st.text_area(
        "Review and Edit Your Draft",
        value=st.session_state["legal_draft"],
        height=600
    )

    st.download_button(
        label="Download Legal Draft (.txt)",
        data=edited_draft,
        file_name=f"{draft_type.replace(' ', '_')}.txt",
        mime="text/plain",
        use_container_width=True
    )

    st.info(
        "Please review the draft carefully. Verify legal provisions, "
        "court jurisdiction, limitation periods, facts, and "
        "procedural requirements with a qualified Pakistani advocate."
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align: center; padding: 10px;">
        <p style="font-size: 14px; color: gray;">
            ⚖️ Pakistani Legal Drafting AI
        </p>
        <p style="font-size: 15px; font-weight: bold;">
            This app is made by Shahid Khan.
        </p>
        <p style="font-size: 12px; color: gray;">
            Powered by Groq AI and Streamlit
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
