import pandas as pd
import plotly.express as px
import json
import uuid
from pathlib import Path

import streamlit as st

from content import ARCHETYPES

from models import (
    Option,
    Question,
)

from pdf_generator import (
    generate_pdf,
)

from scoring import (
    generate_result,
)

from state import (
    assessment_complete,
    complete_assessment,
    current_question_index,
    get_response,
    init_state,
    next_question,
    previous_question,
    progress_percentage,
    reset_state,
    save_response,
)


# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Geography of the Soul Audit",
    page_icon="assets/bethesda_logo.jpeg",
    layout="centered",
)


# --------------------------------------------------
# STYLING
# --------------------------------------------------

st.markdown(
    """
    <style>

    .main {
        background-color: #fdfcfb;
    }

    h1, h2, h3 {
        color: #2C3E50;
    }

    .stButton > button {
        width: 100%;
        border-radius: 8px;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# QUESTION LOADING
# --------------------------------------------------

@st.cache_data
def load_questions() -> list[Question]:

    questions_file = (
        Path(__file__).parent
        / "data"
        / "questions.json"
    )

    with open(
        questions_file,
        "r",
        encoding="utf-8",
    ) as file:

        raw_questions = json.load(file)

    questions: list[Question] = []

    for item in raw_questions:

        options = [
            Option(
                label=option["label"],
                value=option["value"],
            )
            for option in item["options"]
        ]

        questions.append(
            Question(
                id=item["id"],
                dimension=item["dimension"],
                text=item["text"],
                weight=item["weight"],
                options=options,
            )
        )

    return questions


# --------------------------------------------------
# HEADER
# --------------------------------------------------

def render_header() -> None:

    st.image(
        "assets/bethesda_logo.jpeg",
        width=125,
    )

    st.title(
        "Geography of the Soul Audit"
    )

    st.caption(
        "A Pool of Bethesda Spiritual Formation Assessment"
    )

    st.markdown(
        """
**Moving from the Pool to the Field through Learning**

This assessment helps identify your current
Spiritual Geography and the distance between
your present posture and mature stewardship.

There are no right or wrong answers.

Answer according to your current reality.
"""
    )


# --------------------------------------------------
# QUESTION FLOW
# --------------------------------------------------

def render_questionnaire(
    questions: list[Question],
) -> None:

    index = current_question_index()

    question = questions[index]

    progress = progress_percentage(
        len(questions)
    )

    st.progress(
        progress / 100
    )

    st.caption(
        f"{progress}% Complete"
    )

    st.info(
        "Responses are automatically saved."
    )

    st.divider()

    st.subheader(
        question.text
    )

    current_response = (
        get_response(
            index,
            0,
        )
    )

    with st.form(
        f"question_{question.id}"
    ):

        selected_value = st.radio(
            "Select your response:",
            options=[
                option.value
                for option
                in question.options
            ],
            index=current_response,
            format_func=lambda value:
                next(
                    option.label
                    for option
                    in question.options
                    if option.value == value
                ),
        )

        col1, col2 = st.columns(2)

        with col1:

            previous_clicked = (
                st.form_submit_button(
                    "Previous"
                )
            )

        with col2:

            next_clicked = (
                st.form_submit_button(
                    "Next"
                )
            )

    if previous_clicked:

        save_response(
            index,
            selected_value,
        )

        previous_question()

        st.rerun()


    if next_clicked:

        save_response(
            index,
            selected_value,
        )

        next_question(
            len(questions)
        )

        st.rerun()


# --------------------------------------------------
# RESULTS
# --------------------------------------------------

def render_results(
    questions: list[Question],
) -> None:

    result = generate_result(
        st.session_state.responses,
        questions,
    )

    primary_archetype = (
        ARCHETYPES[
            result.primary_archetype
        ]
    )

    if (
        not st.session_state.result_id
    ):

        complete_assessment(
            str(uuid.uuid4())[:8]
        )

    st.success(
        (
            "Assessment Complete | "
            f"Result ID: "
            f"{st.session_state.result_id}"
        )
    )

    # ----------------------------------------
    # PRIMARY RESULT
    # ----------------------------------------

    st.header(
        f"Primary Archetype: "
        f"{primary_archetype.name}"
    )

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Primary Similarity",
            f"{result.primary_match_score:.1f}%"
        )

    with col2:

        st.metric(
            "Overall Alignment",
            f"{result.normalized_profile.overall_percentage:.1f}%"
        )

    st.caption(
        (
            "Similarity percentages reflect how "
            "closely your assessment profile aligns "
            "with the archetype model."
        )
    )

    if result.secondary_archetype:

        secondary = ARCHETYPES[
            result.secondary_archetype
        ]

        st.info(
            (
                f"Secondary Archetype: "
                f"{secondary.name} "
                f"({result.secondary_match_score:.1f}% similarity)"
            )
        )

    
    # ----------------------------------------
    # PROFILE
    # ----------------------------------------

    st.subheader(
        "Diagnostic Profile"
    )

    profile = (
        result.normalized_profile
    )

    st.metric(
        "Overall Profile Alignment",
        f"{profile.overall_percentage:.1f}%"
    )

    if profile.overall_percentage >= 80:

        st.success(
            "Strong alignment with your primary archetype."
        )

    elif profile.overall_percentage >= 60:

        st.info(
            "Moderate alignment with your primary archetype."
        )

    else:

        st.warning(
            "Your profile shows a blend of multiple archetypes."
        )

    chart_data = pd.DataFrame(
        {
            "Dimension": [
                "Motivation",
                "Activity",
                "Maturity",
                "Stance",
            ],
            "Score": [
                profile.motivation_pct,
                profile.activity_pct,
                profile.maturity_pct,
                profile.stance_pct,
            ],
        }
    )

    fig = px.bar(
        chart_data,
        x="Score",
        y="Dimension",
        orientation="h",
        text="Score",
    )

    fig.update_traces(
        texttemplate="%{x:.1f}%",
        textposition="outside",
    )

    fig.update_layout(
        xaxis_title="Alignment %",
        yaxis_title="",
        height=350,
        showlegend=False,
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )

    st.caption(
        "Dimension scores shown as percentages."
    )

    st.subheader(
        "Dimension Breakdown"
    )

    st.write(
        f"Motivation: {profile.motivation_pct:.1f}%"
    )

    st.write(
        f"Activity: {profile.activity_pct:.1f}%"
    )

    st.write(
        f"Maturity: {profile.maturity_pct:.1f}%"
    )

    st.write(
        f"Stance: {profile.stance_pct:.1f}%"
    )

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Strongest Dimension",
            profile.strongest_dimension,
        )

    with col2:

        st.metric(
            "Weakest Dimension",
            profile.weakest_dimension,
        )

    st.divider()

    # ----------------------------------------
    # SECONDARY ARCHETYPE
    # ----------------------------------------

    if result.secondary_archetype:

        secondary = ARCHETYPES[
            result.secondary_archetype
        ]

        with st.expander(
            "Secondary Archetype Influence"
        ):

            st.caption(
                (
                    "This archetype represents the "
                    "second-closest profile match."
                )
            )

            st.write(
                f"**{secondary.name}**"
            )

            st.write(
                (
                    f"Match Score: "
                    f"{result.secondary_match_score:.1f}%"
                )
            )

            st.write(
                secondary.diagnosis
            )

    # ----------------------------------------
    # DIAGNOSIS
    # ----------------------------------------

    left, right = st.columns(2)

    with left:

        st.subheader(
            "The Diagnosis"
        )

        st.write(
            primary_archetype.diagnosis
        )

    with right:

        st.subheader(
            "Spiritual Entropy Point"
        )

        st.write(
            primary_archetype.entropy
        )

    st.subheader(
        "The Metabolic Gap"
    )

    st.info(
        primary_archetype.metabolic_gap
    )

    st.divider()

    # ----------------------------------------
    # STRENGTHS
    # ----------------------------------------

    st.subheader(
        "Current Strengths"
    )

    for strength in (
        primary_archetype.strengths
    ):

        st.success(
            strength
        )

    # ----------------------------------------
    # WARNINGS
    # ----------------------------------------

    st.subheader(
        "Growth Watch Areas"
    )

    for warning in (
        primary_archetype.warnings
    ):

        st.warning(
            warning
        )

    # ----------------------------------------
    # LABORS
    # ----------------------------------------

    st.subheader(
        "Your Three Immediate Labors"
    )

    for idx, labor in enumerate(
        primary_archetype.labors,
        start=1,
    ):

        st.write(
            f"{idx}. {labor}"
        )

    st.divider()

    # ----------------------------------------
    # GROWTH PATH
    # ----------------------------------------

    st.subheader(
        "Growth Path"
    )

    if (
        primary_archetype.next_stage
    ):

        next_stage = (
            ARCHETYPES[
                primary_archetype.next_stage
            ]
        )

        st.info(
            (
                "Your strongest opportunity "
                "for continued development "
                f"is represented by "
                f"**{next_stage.name}**."
            )
        )

        with st.expander(
            "Learn About This Stage"
        ):

            st.write(
                next_stage.diagnosis
            )

    else:

        st.success(
            (
                "You currently occupy "
                "the highest defined growth "
                "stage in this framework."
            )
        )

    st.divider()

    # ----------------------------------------
    # TECHNICAL DETAILS
    # ----------------------------------------

    with st.expander(
        "Technical Assessment Details"
    ):

        raw = result.raw_profile

        st.write(
            f"Motivation: {raw.motivation}"
        )

        st.write(
            f"Activity: {raw.activity}"
        )

        st.write(
            f"Maturity: {raw.maturity}"
        )

        st.write(
            f"Stance: {raw.stance}"
        )

        st.write(
            f"Total Score: {raw.total_score}"
        )

        st.write(
            result.normalized_profile.as_dict()
        )

    # ----------------------------------------
    # PDF EXPORT
    # ----------------------------------------

    pdf_buffer = generate_pdf(
        result=result,
        archetype=primary_archetype,
    )

    st.download_button(
        label="Download Audit Report",
        data=pdf_buffer,
        file_name="soul_audit_report.pdf",
        mime="application/pdf",
    )

    st.divider()

    # ----------------------------------------
    # CTA
    # ----------------------------------------

    st.header(
        "Continue Your Journey"
    )

    st.write(
        """
Explore the theology of the Pool of Bethesda
and discover how to move from passive waiting
toward active stewardship.
"""
    )

    st.markdown(
        "[Visit the Book Page](https://www.daryl-horton.com/books/pool-of-bethesda)"
    )

    st.divider()

    if st.button(
        "Start New Assessment"
    ):

        reset_state()


# --------------------------------------------------
# MAIN
# --------------------------------------------------

def main() -> None:

    init_state()

    questions = load_questions()

    render_header()

    if assessment_complete():

        render_results(
            questions
        )

    else:

        render_questionnaire(
            questions
        )


if __name__ == "__main__":

    main()
