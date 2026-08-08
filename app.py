import streamlit as st

# ==========================================================
# PAGE
# ==========================================================

st.set_page_config(
    page_title="Breast Cancer Tx",
    page_icon="🎗️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ==========================================================
# MOBILE CSS
# ==========================================================

st.markdown("""
<style>
.block-container {
    max-width: 650px;
    padding-top: 1rem;
    padding-left: 1rem;
    padding-right: 1rem;
    padding-bottom: 5rem;
}

h1 {font-size: 1.65rem !important;}
h2 {font-size: 1.35rem !important;}
h3 {font-size: 1.15rem !important;}

.stButton > button {
    width: 100%;
    min-height: 54px;
    border-radius: 14px;
    font-weight: 700;
}

.result-card {
    border: 1px solid #888;
    border-radius: 14px;
    padding: 16px;
    margin: 10px 0;
}

.green-card {
    border: 2px solid #2e8b57;
    border-radius: 14px;
    padding: 16px;
    margin: 10px 0;
}

.orange-card {
    border: 2px solid #e6a23c;
    border-radius: 14px;
    padding: 16px;
    margin: 10px 0;
}

.red-card {
    border: 2px solid #d9534f;
    border-radius: 14px;
    padding: 16px;
    margin: 10px 0;
}

.badge {
    display:inline-block;
    border:1px solid #999;
    border-radius:20px;
    padding:4px 10px;
    margin:3px;
    font-size:0.85rem;
}

footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)


# ==========================================================
# HELPER FUNCTIONS
# ==========================================================

def card(title, body, card_type="result"):
    css = {
        "result": "result-card",
        "green": "green-card",
        "orange": "orange-card",
        "red": "red-card"
    }[card_type]

    st.markdown(
        f"""
        <div class="{css}">
        <b>{title}</b><br><br>
        {body}
        </div>
        """,
        unsafe_allow_html=True
    )


def bullet(items):
    return "<br>".join([f"• {x}" for x in items])


# ==========================================================
# HEADER
# ==========================================================

st.title("🎗️ Breast Cancer Treatment")
st.caption("NCCN 2026-aligned clinical decision support")

st.warning(
    "⚠️ 교육 및 임상 의사결정 보조용입니다. "
    "NCCN 원문을 대체하지 않습니다. 병기, 병리, 환자 상태 및 "
    "최신 NCCN 버전을 반드시 확인하세요."
)


# ==========================================================
# STEP 1 — DISEASE SETTING
# ==========================================================

st.header("1. Disease setting")

setting = st.radio(
    "질환 상태",
    [
        "DCIS",
        "Invasive · Nonmetastatic",
        "Recurrent / Metastatic"
    ]
)


# ==========================================================
# DCIS
# ==========================================================

if setting == "DCIS":

    st.header("DCIS")

    surgery = st.radio(
        "수술 방법",
        [
            "Breast-conserving surgery (BCS)",
            "Mastectomy",
            "아직 결정 전"
        ]
    )

    er_positive = st.checkbox("ER positive")
    margin_clear = st.checkbox("Negative surgical margin", value=True)

    if st.button("치료 알고리즘 보기", type="primary"):

        st.subheader("📋 Treatment pathway")

        if surgery == "Breast-conserving surgery (BCS)":

            card(
                "① Local therapy",
                bullet([
                    "Breast-conserving surgery",
                    "수술 후 whole-breast RT 필요성을 평가",
                    "일부 매우 저위험군에서는 RT omission을 개별적으로 고려"
                ]),
                "green"
            )

            if not margin_clear:
                card(
                    "⚠️ Margin",
                    "Positive/insufficient margin이면 re-excision 필요성을 평가합니다.",
                    "orange"
                )

        elif surgery == "Mastectomy":

            card(
                "① Local therapy",
                bullet([
                    "Total mastectomy",
                    "DCIS만 있는 경우 일반적으로 mastectomy 후 RT는 필요하지 않음",
                    "Mastectomy 시행 시 SLNB 필요성을 수술 전에 평가"
                ]),
                "green"
            )

        else:

            card(
                "① Surgery",
                bullet([
                    "BCS + RT",
                    "또는 mastectomy",
                    "병변 범위, breast-to-tumor ratio, 환자 선호를 고려"
                ])
            )

        if er_positive:

            card(
                "② Endocrine risk reduction",
                bullet([
                    "ER+ DCIS에서는 endocrine therapy 고려",
                    "Tamoxifen 또는 폐경 상태에 따른 적절한 endocrine strategy",
                    "목적: ipsilateral/contralateral breast event 감소"
                ])
            )


# ==========================================================
# INVASIVE NONMETASTATIC
# ==========================================================

elif setting == "Invasive · Nonmetastatic":

    st.header("2. Tumor biology")

    hr = st.radio(
        "Hormone receptor",
        ["HR positive", "HR negative"]
    )

    her2 = st.radio(
        "HER2",
        ["HER2 positive", "HER2 negative"]
    )

    st.header("3. Clinical stage")

    tumor = st.selectbox(
        "Clinical tumor size",
        [
            "T1a (≤0.5 cm)",
            "T1b (>0.5–1 cm)",
            "T1c (>1–2 cm)",
            "T2 (>2–5 cm)",
            "T3 (>5 cm)",
            "T4 / inflammatory"
        ]
    )

    node = st.selectbox(
        "Clinical nodal status",
        [
            "cN0",
            "cN1",
            "cN2–3"
        ]
    )

    menopause = st.radio(
        "Menopausal status",
        [
            "Premenopausal",
            "Postmenopausal"
        ]
    )

    grade = st.selectbox(
        "Histologic grade",
        ["Grade 1", "Grade 2", "Grade 3", "Unknown"]
    )

    st.header("4. Molecular / genetic")

    brca = st.radio(
        "Germline BRCA1/2",
        [
            "Negative / unknown",
            "Pathogenic variant"
        ]
    )

    oncotype = None

    if hr == "HR positive" and her2 == "HER2 negative":
        oncotype = st.selectbox(
            "Oncotype DX / genomic assay",
            [
                "Not performed",
                "Low genomic risk",
                "Intermediate / uncertain",
                "High genomic risk"
            ]
        )

    if st.button(
        "🎗️ 치료 알고리즘 보기",
        type="primary"
    ):

        st.divider()

        # ==================================================
        # HR+ / HER2-
        # ==================================================

        if hr == "HR positive" and her2 == "HER2 negative":

            st.header("HR+ / HER2−")

            high_clinical_risk = (
                node != "cN0"
                or tumor in [
                    "T3 (>5 cm)",
                    "T4 / inflammatory"
                ]
                or grade == "Grade 3"
            )

            # ----------------------------------------------
            # Preoperative
            # ----------------------------------------------

            card(
                "① Initial strategy",
                bullet([
                    "대부분의 operable HR+/HER2− breast cancer에서는 surgery-first 전략을 고려",
                    "종양 축소가 필요하면 neoadjuvant systemic therapy 고려",
                    "특히 postmenopausal HR+ 환자에서는 selected case에서 neoadjuvant endocrine therapy 고려"
                ]),
                "green"
            )

            # ----------------------------------------------
            # Surgery
            # ----------------------------------------------

            card(
                "② Surgery",
                bullet([
                    "Breast-conserving surgery + appropriate axillary staging",
                    "또는 mastectomy",
                    "임상적 node status에 따라 SLNB/axillary management 결정"
                ])
            )

            # ----------------------------------------------
            # Endocrine
            # ----------------------------------------------

            endocrine = []

            if menopause == "Premenopausal":
                endocrine = [
                    "Tamoxifen",
                    "또는 ovarian function suppression (OFS) + tamoxifen",
                    "고위험군: OFS + aromatase inhibitor 고려"
                ]

            else:
                endocrine = [
                    "Aromatase inhibitor 기반 endocrine therapy",
                    "또는 적절한 sequential tamoxifen/AI 전략"
                ]

            card(
                "③ Adjuvant endocrine therapy",
                bullet(endocrine),
                "green"
            )

            # ----------------------------------------------
            # Chemotherapy / genomic assay
            # ----------------------------------------------

            if oncotype == "High genomic risk":

                card(
                    "④ Chemotherapy",
                    "Genomic high-risk → adjuvant chemotherapy를 적극적으로 고려합니다.",
                    "orange"
                )

            elif oncotype == "Low genomic risk":

                card(
                    "④ Chemotherapy",
                    "Genomic low-risk이면 임상병리학적 위험과 함께 chemotherapy 생략 가능성을 평가합니다."
                )

            else:

                card(
                    "④ Genomic assay",
                    bullet([
                        "HR+/HER2− early breast cancer에서는 적절한 환자에서 multigene assay가 chemotherapy 결정에 도움",
                        "node status와 menopausal status를 함께 고려"
                    ])
                )

            # ----------------------------------------------
            # CDK4/6
            # ----------------------------------------------

            if high_clinical_risk:

                card(
                    "⑤ Adjuvant CDK4/6 inhibitor",
                    bullet([
                        "Endocrine therapy + adjuvant CDK4/6 inhibitor 적응증 평가",
                        "Abemaciclib: node-positive high-risk disease 중심",
                        "Ribociclib: stage II–III의 보다 넓은 고위험/중간위험 환자군에서 적응 가능성 평가",
                        "정확한 eligibility는 최종 pathologic stage와 최신 NCCN criteria 확인"
                    ]),
                    "orange"
                )

            # ----------------------------------------------
            # BRCA
            # ----------------------------------------------

            if brca == "Pathogenic variant" and high_clinical_risk:

                card(
                    "⑥ Germline BRCA1/2",
                    bullet([
                        "HER2-negative high-risk early breast cancer",
                        "gBRCA1/2 pathogenic variant이면 adjuvant olaparib 적응 여부 평가"
                    ]),
                    "orange"
                )

            # ----------------------------------------------
            # RT
            # ----------------------------------------------

            card(
                "⑦ Radiation therapy",
                bullet([
                    "BCS 후에는 대부분 adjuvant breast RT 평가",
                    "Mastectomy 후에는 tumor size, node positivity, margin 등을 바탕으로 PMRT 판단"
                ])
            )


        # ==================================================
        # HER2+
        # ==================================================

        elif her2 == "HER2 positive":

            st.header("HER2-positive")

            large_or_node = (
                tumor in [
                    "T2 (>2–5 cm)",
                    "T3 (>5 cm)",
                    "T4 / inflammatory"
                ]
                or node != "cN0"
            )

            if large_or_node:

                card(
                    "① Preferred sequence",
                    bullet([
                        "Neoadjuvant systemic therapy 우선 고려",
                        "Chemotherapy + HER2-directed therapy",
                        "고위험 disease에서는 trastuzumab + pertuzumab 기반 치료 고려"
                    ]),
                    "green"
                )

                card(
                    "② Surgery",
                    "Neoadjuvant therapy 후 breast surgery + appropriate axillary surgery"
                )

                card(
                    "③ Pathologic response에 따라 분기",
                    bullet([
                        "pCR → HER2-directed therapy를 완료하도록 continuation",
                        "Residual invasive disease → adjuvant T-DM1을 주요 옵션으로 평가"
                    ]),
                    "orange"
                )

            else:

                card(
                    "① Small node-negative HER2+ tumor",
                    bullet([
                        "Surgery-first 접근 가능",
                        "최종 tumor size/pathology에 따라 paclitaxel + trastuzumab 등 less-intensive HER2-directed adjuvant regimen 평가"
                    ]),
                    "green"
                )

            if hr == "HR positive":

                card(
                    "④ HR+/HER2+",
                    "HER2-directed systemic therapy 이후/병행 계획에 따라 adjuvant endocrine therapy도 시행합니다."
                )

            card(
                "⑤ Radiation",
                bullet([
                    "BCS 후 breast RT 평가",
                    "Mastectomy 후 node/tumor burden에 따라 PMRT 판단"
                ])
            )


        # ==================================================
        # TNBC
        # ==================================================

        else:

            st.header("Triple-negative breast cancer")

            stage2plus = (
                tumor in [
                    "T2 (>2–5 cm)",
                    "T3 (>5 cm)",
                    "T4 / inflammatory"
                ]
                or node != "cN0"
            )

            if stage2plus:

                card(
                    "① Neoadjuvant therapy",
                    bullet([
                        "Stage II–III TNBC에서는 neoadjuvant systemic therapy가 중요한 전략",
                        "Pembrolizumab + chemotherapy 기반 perioperative regimen 적응 여부 평가"
                    ]),
                    "green"
                )

                card(
                    "② Surgery",
                    "Neoadjuvant therapy 후 breast + axillary surgery"
                )

                card(
                    "③ Post-neoadjuvant",
                    bullet([
                        "Pembrolizumab 기반 perioperative 치료를 사용했다면 수술 후 continuation 평가",
                        "Residual disease가 있으면 추가 systemic therapy 필요성 평가",
                        "적절한 환자에서 capecitabine 고려",
                        "gBRCA1/2 high-risk HER2-negative disease이면 olaparib 적응 여부 평가"
                    ]),
                    "orange"
                )

            else:

                if tumor == "T1a (≤0.5 cm)":

                    card(
                        "① T1aN0",
                        "Surgery가 중심이며 routine systemic chemotherapy의 이득은 제한적일 수 있습니다.",
                        "green"
                    )

                elif tumor == "T1b (>0.5–1 cm)":

                    card(
                        "① T1bN0",
                        "Surgery 후 clinicopathologic risk를 바탕으로 adjuvant chemotherapy를 개별적으로 고려합니다.",
                        "green"
                    )

                else:

                    card(
                        "① T1c TNBC",
                        bullet([
                            "Systemic chemotherapy 중요",
                            "neoadjuvant vs surgery-first sequencing을 tumor/node 상황에 따라 결정"
                        ]),
                        "green"
                    )

            if brca == "Pathogenic variant":

                card(
                    "④ BRCA pathway",
                    "High-risk HER2-negative early breast cancer라면 adjuvant olaparib eligibility를 확인합니다.",
                    "orange"
                )

            card(
                "⑤ Radiation",
                "BCS 및 nodal/tumor burden에 따라 adjuvant RT를 결정합니다."
            )


# ==========================================================
# METASTATIC
# ==========================================================

else:

    st.header("2. Metastatic biomarkers")

    hr = st.radio(
        "Hormone receptor",
        ["HR positive", "HR negative"]
    )

    her2_status = st.selectbox(
        "HER2",
        [
            "HER2 positive",
            "HER2-low",
            "HER2-ultralow",
            "HER2-0 / negative"
        ]
    )

    visceral_crisis = st.checkbox(
        "🚨 Visceral crisis / rapidly progressive disease"
    )

    brca = st.checkbox(
        "gBRCA1/2 pathogenic variant"
    )

    pik3ca = st.checkbox(
        "PIK3CA mutation"
    )

    esr1 = st.checkbox(
        "ESR1 mutation"
    )

    pdl1 = False

    if hr == "HR negative":

        pdl1 = st.checkbox(
            "PD-L1 positive (CPS ≥10)"
        )

    if st.button(
        "🎗️ Metastatic treatment 보기",
        type="primary"
    ):

        # ==================================================
        # HER2+
        # ==================================================

        if her2_status == "HER2 positive":

            st.header("HER2-positive metastatic")

            card(
                "1L",
                bullet([
                    "HER2-directed combination systemic therapy",
                    "Trastuzumab + pertuzumab + taxane 기반 전략을 주요 option으로 평가"
                ]),
                "green"
            )

            card(
                "After progression",
                bullet([
                    "Trastuzumab deruxtecan (T-DXd) 기반 전략 평가",
                    "이후 tucatinib + trastuzumab + capecitabine 등 HER2-directed options를 prior therapy/CNS disease에 따라 고려"
                ]),
                "orange"
            )

        # ==================================================
        # HR+/HER2-
        # ==================================================

        elif hr == "HR positive":

            st.header("HR+ / HER2− metastatic")

            if not visceral_crisis:

                card(
                    "1L principle",
                    bullet([
                        "Endocrine therapy + CDK4/6 inhibitor가 핵심 initial strategy",
                        "Endocrine sensitivity, prior adjuvant therapy, menopausal status를 바탕으로 endocrine partner 선택"
                    ]),
                    "green"
                )

            else:

                card(
                    "🚨 Visceral crisis",
                    "빠른 disease control이 필요한 경우 chemotherapy 기반 전략을 우선적으로 평가합니다.",
                    "red"
                )

            card(
                "Progression 후 molecular testing",
                bullet([
                    "ESR1",
                    "PIK3CA",
                    "AKT1/PTEN",
                    "gBRCA1/2",
                    "HER2-low / ultralow status"
                ])
            )

            if esr1:
                card(
                    "ESR1 mutation",
                    "Oral SERD 기반 targeted endocrine strategy를 평가합니다.",
                    "orange"
                )

            if pik3ca:
                card(
                    "PIK3CA mutation",
                    "PI3K-pathway targeted therapy + endocrine therapy 적응 여부를 평가합니다.",
                    "orange"
                )

            if brca:
                card(
                    "gBRCA1/2",
                    "PARP inhibitor 기반 치료를 고려합니다.",
                    "orange"
                )

            if her2_status in [
                "HER2-low",
                "HER2-ultralow"
            ]:

                card(
                    "HER2-low / ultralow",
                    "적절한 prior endocrine/systemic therapy 이후 T-DXd eligibility를 평가합니다.",
                    "orange"
                )

            card(
                "Later line",
                bullet([
                    "Antibody-drug conjugate",
                    "Single-agent chemotherapy",
                    "이전 치료와 biomarker에 따른 targeted therapy"
                ])
            )


        # ==================================================
        # METASTATIC TNBC
        # ==================================================

        else:

            st.header("Metastatic TNBC")

            if pdl1:

                card(
                    "PD-L1 CPS ≥10",
                    bullet([
                        "Pembrolizumab-containing first-line strategy 평가",
                        "2026 NCCN에서는 first-line TNBC systemic options가 빠르게 변화하고 있으므로 최신 버전 확인 필수"
                    ]),
                    "green"
                )

            else:

                card(
                    "PD-L1 negative",
                    bullet([
                        "Chemotherapy/ADC 기반 first-line strategy",
                        "2026 NCCN에서 sacituzumab govitecan의 earlier-line positioning이 변화했으므로 최신 guideline 확인"
                    ]),
                    "green"
                )

            if brca:

                card(
                    "gBRCA1/2",
                    "PARP inhibitor eligibility를 확인합니다.",
                    "orange"
                )

            card(
                "Progression",
                bullet([
                    "Sacituzumab govitecan 등 ADC",
                    "HER2-low이면 T-DXd가 가능한 임상 상황 평가",
                    "Single-agent chemotherapy",
                    "Clinical trial"
                ])
            )


# ==========================================================
# REFERENCE / DISCLAIMER
# ==========================================================

st.divider()

with st.expander("📚 About this algorithm"):

    st.write(
        """
        이 앱은 NCCN Breast Cancer guideline의 임상적 의사결정 구조를
        교육 목적으로 요약한 decision-support prototype입니다.

        NCCN guideline의 표, 알고리즘 또는 문구를 그대로 복제하지 않습니다.

        실제 치료 결정 시에는 다음을 추가로 확인해야 합니다.

        • 정확한 AJCC anatomic/prognostic stage  
        • 최종 pathology  
        • ER/PR/HER2 assay  
        • menopausal status  
        • performance status / comorbidity  
        • germline testing  
        • genomic assay  
        • prior systemic therapy  
        • radiation history  
        • pregnancy/fertility considerations  
        • 최신 NCCN guideline version
        """
    )

st.caption(
    "Clinical decision-support prototype · NCCN-aligned · "
    "Not a substitute for the complete NCCN guideline."
)