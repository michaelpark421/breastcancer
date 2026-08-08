import math
import streamlit as st

# ============================================================
# CONFIG
# ============================================================

st.set_page_config(
    page_title="Breast Cancer Tx 2026",
    page_icon="🎗️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
.block-container {
    max-width: 720px;
    padding-top: 1rem;
    padding-left: 1rem;
    padding-right: 1rem;
    padding-bottom: 5rem;
}

h1 {font-size:1.65rem !important;}
h2 {font-size:1.35rem !important;}
h3 {font-size:1.1rem !important;}

.stButton > button {
    width:100%;
    min-height:56px;
    border-radius:14px;
    font-weight:700;
}

.card {
    border:1px solid #999;
    border-radius:14px;
    padding:15px;
    margin:10px 0;
}

.green {
    border:2px solid #29966f;
    border-radius:14px;
    padding:15px;
    margin:10px 0;
}

.orange {
    border:2px solid #e0a02b;
    border-radius:14px;
    padding:15px;
    margin:10px 0;
}

.red {
    border:2px solid #d9534f;
    border-radius:14px;
    padding:15px;
    margin:10px 0;
}

.drug {
    font-size:1.05rem;
    font-weight:700;
}

footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)


# ============================================================
# HELPERS
# ============================================================

def card(title, text, color="card"):
    st.markdown(
        f"""
        <div class="{color}">
        <b>{title}</b><br><br>{text}
        </div>
        """,
        unsafe_allow_html=True
    )


def bullets(items):
    return "<br>".join([f"• {x}" for x in items])


def bsa_mosteller(height_cm, weight_kg):
    return math.sqrt(height_cm * weight_kg / 3600)


# ============================================================
# REGIMEN LIBRARY
#
# 실제 처방 전:
# - 병원 chemotherapy protocol
# - CBC/CMP
# - renal/hepatic function
# - LVEF
# - allergy
# - toxicity
# - drug interactions
# 반드시 확인
# ============================================================

REGIMENS = {

    # --------------------------------------------------------
    # HR+/HER2- / HER2-negative chemotherapy
    # --------------------------------------------------------

    "TC x4": {
        "title": "TC × 4",
        "setting": "Adjuvant HER2-negative",
        "schedule": "q21 days × 4 cycles",
        "drugs": [
            ("Docetaxel", "75 mg/m² IV", "Day 1"),
            ("Cyclophosphamide", "600 mg/m² IV", "Day 1"),
        ],
        "support": [
            "Primary G-CSF prophylaxis 필요성 평가",
            "Docetaxel dexamethasone premedication",
        ],
        "monitor": [
            "CBC",
            "LFT",
            "febrile neutropenia",
            "neuropathy",
            "edema"
        ]
    },

    "AC-T q3w": {
        "title": "AC → Paclitaxel",
        "setting": "Adjuvant / neoadjuvant HER2-negative",
        "schedule": "AC q21d ×4 → paclitaxel",
        "drugs": [
            ("Doxorubicin", "60 mg/m² IV", "Day 1 × 4"),
            ("Cyclophosphamide", "600 mg/m² IV", "Day 1 × 4"),
            ("Paclitaxel", "80 mg/m² IV", "weekly × 12"),
        ],
        "support": [
            "Anthracycline antiemetic prophylaxis",
            "Paclitaxel hypersensitivity premedication",
        ],
        "monitor": [
            "Baseline cardiac function",
            "CBC",
            "neuropathy",
            "anthracycline cumulative dose"
        ]
    },

    "ddAC-T": {
        "title": "Dose-dense AC → Paclitaxel",
        "setting": "High-risk adjuvant/neoadjuvant",
        "schedule": "q14 days",
        "drugs": [
            ("Doxorubicin", "60 mg/m² IV", "Day 1 q14d ×4"),
            ("Cyclophosphamide", "600 mg/m² IV", "Day 1 q14d ×4"),
            ("Paclitaxel", "175 mg/m² IV", "Day 1 q14d ×4"),
        ],
        "support": [
            "G-CSF support 필수",
            "Paclitaxel premedication",
            "Anthracycline antiemetic prophylaxis",
        ],
        "monitor": [
            "CBC",
            "cardiac function",
            "neuropathy",
            "febrile neutropenia"
        ]
    },


    # --------------------------------------------------------
    # HER2+
    # --------------------------------------------------------

    "TH": {
        "title": "Weekly Paclitaxel + Trastuzumab",
        "setting": "Selected small node-negative HER2+",
        "schedule": "Paclitaxel 12 weeks; trastuzumab total ~1 year",
        "drugs": [
            ("Paclitaxel", "80 mg/m² IV", "weekly ×12"),
            ("Trastuzumab", "4 mg/kg IV loading", "first dose"),
            ("Trastuzumab", "2 mg/kg IV", "weekly during paclitaxel"),
            ("Trastuzumab", "6 mg/kg IV", "q3wk thereafter"),
        ],
        "support": [
            "Paclitaxel premedication",
        ],
        "monitor": [
            "LVEF before and during therapy",
            "neuropathy",
            "infusion reaction"
        ]
    },

    "TCHP": {
        "title": "TCHP",
        "setting": "Neoadjuvant HER2+ stage II–III",
        "schedule": "q21 days ×6 cycles",
        "drugs": [
            ("Docetaxel", "75 mg/m² IV", "Day 1"),
            ("Carboplatin", "AUC 6 IV", "Day 1"),
            ("Trastuzumab", "8 mg/kg loading → 6 mg/kg", "q3wk"),
            ("Pertuzumab", "840 mg loading → 420 mg", "q3wk"),
        ],
        "support": [
            "Consider primary G-CSF prophylaxis",
            "Docetaxel premedication",
            "Antiemetic prophylaxis"
        ],
        "monitor": [
            "CBC",
            "renal function",
            "LVEF",
            "diarrhea",
            "neuropathy"
        ]
    },

    "TDXd-THP": {
        "title": "T-DXd → THP (2026 option)",
        "setting": "Neoadjuvant HER2+ stage II–III",
        "schedule": "T-DXd q3wk ×4 → THP q3wk ×4",
        "drugs": [
            ("Fam-trastuzumab deruxtecan", "5.4 mg/kg IV", "q3wk ×4"),
            ("Paclitaxel / taxane", "protocol-specific", "THP phase ×4"),
            ("Trastuzumab", "standard loading/maintenance", "THP phase"),
            ("Pertuzumab", "840 mg → 420 mg", "q3wk"),
        ],
        "support": [
            "Antiemetic prophylaxis",
        ],
        "monitor": [
            "ILD / pneumonitis",
            "CBC",
            "LVEF",
            "LFT"
        ]
    },

    "TDXd-adjuvant": {
        "title": "Adjuvant T-DXd",
        "setting": "Residual HER2+ invasive disease after neoadjuvant therapy",
        "schedule": "q21 days, maximum 14 cycles",
        "drugs": [
            ("Fam-trastuzumab deruxtecan", "5.4 mg/kg IV", "Day 1 q3wk")
        ],
        "support": [
            "Antiemetic prophylaxis"
        ],
        "monitor": [
            "ILD / pneumonitis — 매우 중요",
            "CBC",
            "LVEF",
            "LFT"
        ]
    },

    "T-DM1": {
        "title": "T-DM1",
        "setting": "Historical/alternative post-neoadjuvant HER2+ pathway",
        "schedule": "q21 days × up to 14 cycles",
        "drugs": [
            ("Ado-trastuzumab emtansine", "3.6 mg/kg IV", "Day 1 q3wk")
        ],
        "support": [],
        "monitor": [
            "Platelet",
            "LFT",
            "LVEF",
            "neuropathy"
        ]
    },


    # --------------------------------------------------------
    # TNBC
    # --------------------------------------------------------

    "KEYNOTE522": {
        "title": "KEYNOTE-522–type regimen",
        "setting": "High-risk early TNBC",
        "schedule": "Neoadjuvant 24 weeks → surgery → adjuvant pembrolizumab",
        "drugs": [
            (
                "Pembrolizumab",
                "200 mg IV q3wk",
                "8 neoadjuvant doses"
            ),
            (
                "Paclitaxel",
                "80 mg/m² IV",
                "weekly ×12"
            ),
            (
                "Carboplatin",
                "AUC 5 q3wk ×4 OR AUC 1.5 weekly ×12",
                "with paclitaxel"
            ),
            (
                "Doxorubicin",
                "60 mg/m² IV",
                "q3wk ×4"
            ),
            (
                "Cyclophosphamide",
                "600 mg/m² IV",
                "q3wk ×4"
            ),
            (
                "Pembrolizumab",
                "200 mg IV q3wk",
                "post-op × up to 9 doses"
            ),
        ],
        "support": [
            "Anthracycline antiemetic prophylaxis",
            "Paclitaxel premedication",
            "G-CSF according to regimen/risk",
        ],
        "monitor": [
            "CBC",
            "LFT",
            "TSH/free T4",
            "immune-related adverse events",
            "cardiac function before anthracycline",
            "neuropathy"
        ]
    },


    # --------------------------------------------------------
    # TARGETED / ENDOCRINE
    # --------------------------------------------------------

    "Abemaciclib": {
        "title": "Adjuvant Abemaciclib + Endocrine Therapy",
        "setting": "Eligible high-risk HR+/HER2−",
        "schedule": "Continuous ×2 years",
        "drugs": [
            ("Abemaciclib", "150 mg PO BID", "continuous"),
            ("Endocrine therapy", "standard dose", "concurrent"),
        ],
        "support": [],
        "monitor": [
            "CBC",
            "LFT",
            "diarrhea",
            "VTE",
            "ILD/pneumonitis"
        ]
    },

    "Ribociclib": {
        "title": "Adjuvant Ribociclib + AI",
        "setting": "Eligible stage II–III HR+/HER2−",
        "schedule": "28-day cycle ×3 years",
        "drugs": [
            ("Ribociclib", "400 mg PO daily", "Days 1–21"),
            ("Break", "No ribociclib", "Days 22–28"),
            ("Aromatase inhibitor", "standard dose", "continuous"),
        ],
        "support": [
            "Premenopausal patient: OFS required with AI strategy"
        ],
        "monitor": [
            "CBC",
            "LFT",
            "ECG / QTc",
            "electrolytes",
            "drug interactions"
        ]
    },

    "Olaparib": {
        "title": "Adjuvant Olaparib",
        "setting": "gBRCA1/2 HER2-negative high-risk early breast cancer",
        "schedule": "12 months",
        "drugs": [
            ("Olaparib", "300 mg PO BID", "continuous ×1 year")
        ],
        "support": [],
        "monitor": [
            "CBC",
            "renal function",
            "fatigue/nausea",
            "rare MDS/AML"
        ]
    }
}


# ============================================================
# REGIMEN DISPLAY
# ============================================================

def display_regimen(name, bsa=None):
    r = REGIMENS[name]

    with st.expander(f"💊 {r['title']}", expanded=True):

        st.write(f"**Setting:** {r['setting']}")
        st.write(f"**Schedule:** {r['schedule']}")

        st.markdown("#### Drugs")

        for drug, dose, day in r["drugs"]:
            st.markdown(
                f"**{drug}**  \n"
                f"{dose}  \n"
                f"📅 {day}"
            )

        if r["support"]:
            st.markdown("#### Supportive care")
            for x in r["support"]:
                st.write("•", x)

        st.markdown("#### Monitoring")
        for x in r["monitor"]:
            st.write("•", x)

        if bsa:
            st.caption(
                f"현재 입력 BSA ≈ {bsa:.2f} m². "
                "실제 항암제 mg 계산은 dose reduction, hepatic/renal function, "
                "dose capping 등을 확인한 뒤 처방 protocol에서 최종 확인하세요."
            )


# ============================================================
# HEADER
# ============================================================

st.title("🎗️ Breast Cancer Tx 2026")

st.caption(
    "NCCN 2026-aligned breast cancer clinical decision-support prototype"
)

st.error(
    "⚠️ 실제 chemotherapy order를 자동 생성하는 프로그램이 아닙니다. "
    "아래 용량은 대표적인 regimen의 표준 starting dose입니다. "
    "실제 처방 전 최신 NCCN, 병원 protocol, 허가사항, renal/hepatic function, "
    "CBC, LVEF 및 toxicity를 반드시 확인하세요."
)


# ============================================================
# PATIENT
# ============================================================

st.header("① Patient")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input(
        "Age",
        min_value=18,
        max_value=100,
        value=50
    )

    height = st.number_input(
        "Height (cm)",
        120,
        210,
        165
    )

with col2:
    weight = st.number_input(
        "Weight (kg)",
        30,
        200,
        60
    )

    menopause = st.selectbox(
        "Menopausal status",
        [
            "Premenopausal",
            "Postmenopausal",
            "Male"
        ]
    )

bsa = bsa_mosteller(height, weight)

st.caption(f"Calculated BSA: **{bsa:.2f} m²**")


# ============================================================
# DISEASE
# ============================================================

st.header("② Disease")

setting = st.radio(
    "Disease setting",
    [
        "Early / Locoregional",
        "Metastatic"
    ]
)


# ============================================================
# EARLY
# ============================================================

if setting == "Early / Locoregional":

    histology = st.selectbox(
        "Pathology",
        [
            "Invasive ductal / NST",
            "Invasive lobular",
            "Other invasive carcinoma"
        ]
    )

    cT = st.selectbox(
        "Clinical T",
        [
            "T1a ≤0.5 cm",
            "T1b >0.5–1 cm",
            "T1c >1–2 cm",
            "T2 >2–5 cm",
            "T3 >5 cm",
            "T4 / inflammatory"
        ]
    )

    cN = st.selectbox(
        "Clinical N",
        [
            "cN0",
            "cN1",
            "cN2",
            "cN3"
        ]
    )

    st.header("③ Biology")

    er = st.number_input(
        "ER (%)",
        0,
        100,
        90
    )

    pr = st.number_input(
        "PR (%)",
        0,
        100,
        50
    )

    her2 = st.selectbox(
        "HER2",
        [
            "HER2 negative",
            "HER2 positive"
        ]
    )

    grade = st.selectbox(
        "Grade",
        [
            "1",
            "2",
            "3",
            "Unknown"
        ]
    )

    ki67 = st.number_input(
        "Ki-67 (%)",
        0,
        100,
        20
    )

    brca = st.selectbox(
        "gBRCA1/2",
        [
            "Negative / unknown",
            "Pathogenic variant"
        ]
    )

    hr_positive = (er >= 1 or pr >= 1)

    if her2 == "HER2 positive":
        subtype = "HER2+"

    elif hr_positive:
        subtype = "HR+/HER2−"

    else:
        subtype = "TNBC"

    st.success(f"Subtype → **{subtype}**")


    # ========================================================
    # GENOMIC
    # ========================================================

    oncotype = None

    if subtype == "HR+/HER2−":

        oncotype = st.selectbox(
            "Genomic assay",
            [
                "Not performed",
                "Low genomic risk",
                "Intermediate / contextual",
                "High genomic risk"
            ]
        )


    # ========================================================
    # INITIAL TREATMENT
    # ========================================================

    st.header("④ Treatment timing")

    already_nact = st.checkbox(
        "Neoadjuvant systemic therapy 이미 시행"
    )

    residual = False

    if already_nact:
        residual = st.checkbox(
            "수술 pathology에 residual invasive disease 있음"
        )


    # ========================================================
    # RUN
    # ========================================================

    if st.button(
        "🎗️ 치료 알고리즘 계산",
        type="primary"
    ):

        st.divider()

        # ====================================================
        # HR+ HER2-
        # ====================================================

        if subtype == "HR+/HER2−":

            st.header("🟢 HR+/HER2− pathway")

            high_risk = (
                cN != "cN0"
                or cT in ["T3 >5 cm", "T4 / inflammatory"]
                or grade == "3"
            )

            card(
                "1. Initial local/systemic strategy",
                bullets([
                    "Operable disease에서는 surgery-first가 흔한 전략",
                    "종양 축소가 필요한 selected HR+ disease에서는 neoadjuvant therapy 고려",
                    "특히 postmenopausal strongly HR+ disease에서는 neoadjuvant endocrine therapy도 가능"
                ]),
                "green"
            )

            card(
                "2. Surgery",
                bullets([
                    "BCS + axillary staging 또는 mastectomy",
                    "cN0이면 일반적으로 SLNB 기반 axillary staging",
                    "수술 후 pT/pN에 따라 최종 adjuvant strategy 재평가"
                ])
            )

            # CHEMO
            st.subheader("💉 Chemotherapy")

            if oncotype == "High genomic risk":

                st.warning(
                    "Genomic high risk → chemotherapy benefit를 적극 평가"
                )

                display_regimen("TC x4", bsa)
                display_regimen("ddAC-T", bsa)

            elif high_risk:

                st.info(
                    "Clinical high-risk disease. "
                    "Genomic assay, nodal status, menopausal status와 함께 "
                    "chemotherapy 필요성을 결정합니다."
                )

                display_regimen("TC x4", bsa)
                display_regimen("AC-T q3w", bsa)

            else:

                st.info(
                    "Clinical low-risk라면 endocrine therapy 중심의 "
                    "treatment 가능성을 평가합니다."
                )

            # ENDOCRINE
            st.subheader("🌿 Endocrine therapy")

            if menopause == "Premenopausal":

                card(
                    "Endocrine options",
                    bullets([
                        "Tamoxifen",
                        "또는 OFS + tamoxifen",
                        "higher-risk: OFS + aromatase inhibitor"
                    ]),
                    "green"
                )

            else:

                card(
                    "Endocrine options",
                    bullets([
                        "Aromatase inhibitor-based therapy",
                        "또는 tamoxifen ↔ AI sequential strategy",
                        "총 치료기간 연장 여부는 recurrence risk에 따라 평가"
                    ]),
                    "green"
                )

            # CDK4/6
            st.subheader("🎯 CDK4/6 inhibitor")

            abema_candidate = (
                cN != "cN0"
                and (
                    cT in ["T3 >5 cm", "T4 / inflammatory"]
                    or grade == "3"
                )
            )

            ribo_candidate = (
                cN != "cN0"
                or cT in [
                    "T2 >2–5 cm",
                    "T3 >5 cm",
                    "T4 / inflammatory"
                ]
            )

            if abema_candidate:

                st.success(
                    "Abemaciclib eligibility 평가 필요"
                )

                display_regimen("Abemaciclib")

            else:

                st.info(
                    "현재 입력만으로는 classic high-risk "
                    "abemaciclib pattern이 명확하지 않습니다. "
                    "최종 pT/pN을 포함해 재평가하세요."
                )

            if ribo_candidate:

                st.success(
                    "Adjuvant ribociclib eligibility 평가 필요"
                )

                display_regimen("Ribociclib")

            # BRCA
            if brca == "Pathogenic variant" and high_risk:

                st.subheader("🧬 PARP inhibitor")

                st.warning(
                    "gBRCA1/2 + HER2-negative high-risk disease → "
                    "adjuvant olaparib eligibility 평가"
                )

                display_regimen("Olaparib")

            # RT
            card(
                "Radiation",
                bullets([
                    "BCS 후 adjuvant breast RT 평가",
                    "Mastectomy 후 pT/pN, margin, node burden에 따라 PMRT 평가"
                ])
            )


        # ====================================================
        # HER2+
        # ====================================================

        elif subtype == "HER2+":

            st.header("🔵 HER2+ pathway")

            stage2ish = (
                cT in [
                    "T2 >2–5 cm",
                    "T3 >5 cm",
                    "T4 / inflammatory"
                ]
                or cN != "cN0"
            )

            if not already_nact:

                if stage2ish:

                    card(
                        "1. Preferred concept",
                        "Stage II–III / node-positive HER2+ → "
                        "neoadjuvant HER2-directed systemic therapy를 우선 평가",
                        "green"
                    )

                    st.subheader("💉 Neoadjuvant options")

                    display_regimen("TCHP", bsa)

                    st.info(
                        "2026 FDA-approved option: T-DXd → THP"
                    )

                    display_regimen("TDXd-THP", bsa)

                else:

                    card(
                        "Small node-negative HER2+",
                        "Surgery-first 후 최종 invasive tumor size에 따라 "
                        "de-escalated adjuvant therapy 평가",
                        "green"
                    )

                    display_regimen("TH", bsa)

            else:

                card(
                    "Post-neoadjuvant decision",
                    "수술 pathology의 pCR 여부가 다음 치료를 결정하는 핵심 분기점입니다.",
                    "orange"
                )

                if residual:

                    st.error(
                        "Residual invasive HER2+ disease"
                    )

                    st.write(
                        "2026년에는 adjuvant T-DXd가 새로 승인되어 "
                        "현재 guideline positioning을 반드시 확인해야 합니다."
                    )

                    display_regimen("TDXd-adjuvant", bsa)

                    with st.expander(
                        "기존 T-DM1 pathway도 보기"
                    ):
                        display_regimen("T-DM1", bsa)

                else:

                    st.success(
                        "pCR → trastuzumab ± pertuzumab 기반 "
                        "HER2-directed therapy를 총 약 1년 완료하는 전략 평가"
                    )

            if hr_positive:

                card(
                    "HR+/HER2+",
                    "HER2-directed treatment와 별도로 "
                    "adjuvant endocrine therapy도 필요합니다."
                )

            card(
                "Radiation",
                bullets([
                    "BCS 후 RT",
                    "PMRT는 node/tumor burden 및 response 기반 결정"
                ])
            )


        # ====================================================
        # TNBC
        # ====================================================

        else:

            st.header("🔴 TNBC pathway")

            high_risk_tnbc = (
                cT in [
                    "T2 >2–5 cm",
                    "T3 >5 cm",
                    "T4 / inflammatory"
                ]
                or cN != "cN0"
            )

            if high_risk_tnbc:

                card(
                    "1. Neoadjuvant",
                    "Stage II–III/high-risk TNBC → "
                    "pembrolizumab + chemotherapy 기반 "
                    "perioperative strategy를 평가",
                    "green"
                )

                display_regimen("KEYNOTE522", bsa)

                card(
                    "2. Surgery",
                    "Neoadjuvant systemic therapy 후 breast + axillary surgery"
                )

                if residual:

                    card(
                        "3. Residual disease",
                        bullets([
                            "Post-neoadjuvant systemic treatment 재평가",
                            "Pembrolizumab perioperative course continuation",
                            "capecitabine 적용 여부를 전체 치료전략과 함께 평가",
                            "gBRCA1/2 high-risk이면 olaparib eligibility 평가"
                        ]),
                        "orange"
                    )

            else:

                if cT == "T1a ≤0.5 cm" and cN == "cN0":
                    st.success(
                        "T1aN0 TNBC → surgery 중심. "
                        "Routine chemotherapy benefit는 제한적."
                    )

                elif cT == "T1b >0.5–1 cm" and cN == "cN0":
                    st.info(
                        "T1bN0 → adjuvant chemotherapy 개별화"
                    )

                    display_regimen("TC x4", bsa)

                else:
                    st.warning(
                        "T1c 이상 → chemotherapy 적극 평가"
                    )

                    display_regimen("TC x4", bsa)
                    display_regimen("AC-T q3w", bsa)

            if brca == "Pathogenic variant":

                st.subheader("🧬 gBRCA1/2")

                display_regimen("Olaparib")


# ============================================================
# METASTATIC
# ============================================================

else:

    st.header("② Metastatic biology")

    hr = st.radio(
        "Hormone receptor",
        [
            "HR positive",
            "HR negative"
        ]
    )

    her2 = st.selectbox(
        "HER2",
        [
            "HER2 positive",
            "HER2-low",
            "HER2-ultralow",
            "HER2-0"
        ]
    )

    visceral_crisis = st.checkbox(
        "🚨 Visceral crisis / rapidly progressive organ dysfunction"
    )

    brca = st.checkbox(
        "gBRCA1/2 pathogenic variant"
    )

    esr1 = st.checkbox(
        "ESR1 mutation"
    )

    pik3ca = st.checkbox(
        "PIK3CA mutation"
    )

    akt = st.checkbox(
        "PIK3CA / AKT1 / PTEN alteration"
    )

    pdl1 = False

    if hr == "HR negative":
        pdl1 = st.checkbox(
            "PD-L1 CPS ≥10"
        )

    if st.button(
        "🎗️ Metastatic pathway",
        type="primary"
    ):

        if her2 == "HER2 positive":

            st.header("HER2+ metastatic")

            card(
                "First-line",
                bullets([
                    "HER2-directed systemic therapy가 핵심",
                    "2025–2026 사이 first-line HER2+ landscape가 크게 변경되어 최신 NCCN version 확인 필수",
                    "T-DXd + pertuzumab를 포함한 최신 option 평가"
                ]),
                "green"
            )

        elif hr == "HR positive":

            st.header("HR+/HER2− metastatic")

            if not visceral_crisis:

                card(
                    "First-line principle",
                    "Endocrine therapy + CDK4/6 inhibitor가 기본 전략",
                    "green"
                )

            else:

                card(
                    "Visceral crisis",
                    "빠른 tumor response가 필요한 경우 chemotherapy 전략을 평가",
                    "red"
                )

            if esr1:
                st.info(
                    "ESR1 mutation → oral SERD pathway 평가"
                )

            if pik3ca:
                st.info(
                    "PIK3CA mutation → PI3K-targeted therapy pathway 평가"
                )

            if akt:
                st.info(
                    "PIK3CA/AKT1/PTEN alteration → "
                    "capivasertib + fulvestrant eligibility 평가"
                )

            if brca:
                st.info(
                    "gBRCA1/2 → PARP inhibitor pathway 평가"
                )

            if her2 in [
                "HER2-low",
                "HER2-ultralow"
            ]:
                st.info(
                    "HER2-low/ultralow → appropriate line에서 "
                    "T-DXd eligibility 평가"
                )

        else:

            st.header("Metastatic TNBC")

            if pdl1:
                card(
                    "PD-L1 CPS ≥10",
                    "Pembrolizumab-containing first-line strategy 및 "
                    "2026년 ADC-containing first-line strategy 평가",
                    "green"
                )
            else:
                card(
                    "PD-L1 negative / IO unsuitable",
                    "2026년 sacituzumab govitecan first-line positioning을 "
                    "최신 guideline에서 확인",
                    "green"
                )

            if brca:
                st.info(
                    "gBRCA1/2 → PARP inhibitor eligibility 평가"
                )


# ============================================================
# COMPLETE REGIMEN LIBRARY
# ============================================================

st.divider()

with st.expander("📚 전체 Regimen Library"):

    for name in REGIMENS:
        display_regimen(name, bsa if 'bsa' in locals() else None)


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "Breast Cancer 2026 clinical decision-support prototype. "
    "Not a chemotherapy prescribing system. "
    "Always verify current NCCN version, FDA/Korean labeling, "
    "institutional protocol and patient-specific organ function."
)