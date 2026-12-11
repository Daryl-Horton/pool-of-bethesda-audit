import streamlit as st


STATE_DEFAULTS = {
    "current_step": 0,
    "responses": {},
    "quiz_complete": False,
    "result_id": None,
}


def init_state() -> None:
    """
    Initialize all session state values.
    Safe to call multiple times.
    """

    for key, value in STATE_DEFAULTS.items():

        if key not in st.session_state:
            st.session_state[key] = value


def reset_state() -> None:
    """
    Completely reset the assessment.
    """

    for key, value in STATE_DEFAULTS.items():

        if isinstance(value, dict):
            st.session_state[key] = value.copy()
        else:
            st.session_state[key] = value


def save_response(
    question_index: int,
    response_value: int,
) -> None:
    """
    Save a response for a question.
    """

    st.session_state.responses[
        question_index
    ] = response_value


def get_response(
    question_index: int,
    default: int = 0,
) -> int:
    """
    Retrieve a saved response.
    """

    return st.session_state.responses.get(
        question_index,
        default,
    )


def next_question(
    total_questions: int,
) -> None:
    """
    Advance to the next question.

    If the final question has been completed,
    mark the assessment as complete.
    """

    if (
        st.session_state.current_step
        < total_questions - 1
    ):

        st.session_state.current_step += 1

    else:

        st.session_state.quiz_complete = True


def previous_question() -> None:
    """
    Move to the previous question.
    """

    if st.session_state.current_step > 0:

        st.session_state.current_step -= 1


def complete_assessment(
    result_id: str,
) -> None:
    """
    Store the generated result identifier.
    """

    st.session_state.result_id = result_id

    st.session_state.quiz_complete = True


def current_question_index() -> int:
    """
    Return the active question index.
    """

    return st.session_state.current_step


def assessment_complete() -> bool:
    """
    Determine whether the assessment
    has been completed.
    """

    return st.session_state.quiz_complete


def progress_percentage(
    total_questions: int,
) -> int:
    """
    Return completion percentage.
    """

    current = (
        st.session_state.current_step
        + 1
    )

    return int(
        (current / total_questions)
        * 100
    )


def answered_count() -> int:
    """
    Number of responses collected.
    """

    return len(
        st.session_state.responses
    )
