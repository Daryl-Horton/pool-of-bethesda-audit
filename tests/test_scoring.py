import pytest

from models import (
    ArchetypeName,
    AssessmentProfile,
    NormalizedProfile,
    Option,
    Question,
)

from scoring import (
    calculate_dimension_maximums,
    calculate_match_score,
    calculate_profile,
    determine_primary_archetype,
    determine_secondary_archetype,
    generate_result,
    normalize_profile,
    profile_distance,
    rank_archetypes,
)


# --------------------------------------------------
# TEST FIXTURES
# --------------------------------------------------

def build_full_assessment_questions():
    """
    Mirrors production structure:
    3 questions per dimension.
    """

    questions = []

    dimensions = [
        "motivation",
        "activity",
        "maturity",
        "stance",
    ]

    for dimension in dimensions:

        for index in range(3):

            questions.append(

                Question(
                    id=f"{dimension[:3].upper()}-{index + 1}",
                    dimension=dimension,
                    text=f"{dimension} question",
                    weight=1,
                    options=[
                        Option("No", 0),
                        Option("Yes", 1),
                    ],
                )

            )

    return questions


# --------------------------------------------------
# RAW PROFILE TESTS
# --------------------------------------------------

def test_calculate_profile_all_zero():

    questions = (
        build_full_assessment_questions()
    )

    responses = {
        i: 0
        for i in range(
            len(questions)
        )
    }

    profile = calculate_profile(
        responses,
        questions,
    )

    assert profile.motivation == 0
    assert profile.activity == 0
    assert profile.maturity == 0
    assert profile.stance == 0
    assert profile.total_score == 0


def test_calculate_profile_all_positive():

    questions = (
        build_full_assessment_questions()
    )

    responses = {
        i: 1
        for i in range(
            len(questions)
        )
    }

    profile = calculate_profile(
        responses,
        questions,
    )

    assert profile.motivation == 3
    assert profile.activity == 3
    assert profile.maturity == 3
    assert profile.stance == 3
    assert profile.total_score == 12


# --------------------------------------------------
# DIMENSION MAXIMUMS
# --------------------------------------------------

def test_dimension_maximums():

    questions = (
        build_full_assessment_questions()
    )

    maximums = (
        calculate_dimension_maximums(
            questions
        )
    )

    assert maximums == {

        "motivation": 3,
        "activity": 3,
        "maturity": 3,
        "stance": 3,
    }


# --------------------------------------------------
# NORMALIZATION
# --------------------------------------------------

def test_normalize_profile_100_percent():

    raw_profile = (
        AssessmentProfile(
            motivation=3,
            activity=3,
            maturity=3,
            stance=3,
        )
    )

    questions = (
        build_full_assessment_questions()
    )

    normalized = (
        normalize_profile(
            raw_profile,
            questions,
        )
    )

    assert (
        normalized.motivation_pct
        == 100.0
    )

    assert (
        normalized.activity_pct
        == 100.0
    )

    assert (
        normalized.maturity_pct
        == 100.0
    )

    assert (
        normalized.stance_pct
        == 100.0
    )


def test_normalize_profile_partial():

    raw_profile = (
        AssessmentProfile(
            motivation=3,
            activity=2,
            maturity=1,
            stance=0,
        )
    )

    questions = (
        build_full_assessment_questions()
    )

    normalized = (
        normalize_profile(
            raw_profile,
            questions,
        )
    )

    assert (
        normalized.motivation_pct
        == 100.0
    )

    assert (
        normalized.activity_pct
        == 66.7
    )

    assert (
        normalized.maturity_pct
        == 33.3
    )

    assert (
        normalized.stance_pct
        == 0.0
    )


# --------------------------------------------------
# PROFILE HELPERS
# --------------------------------------------------

def test_profile_strongest_dimension():

    profile = (
        AssessmentProfile(
            motivation=1,
            activity=2,
            maturity=3,
            stance=0,
        )
    )

    assert (
        profile.strongest_dimension
        == "Maturity"
    )


def test_profile_weakest_dimension():

    profile = (
        AssessmentProfile(
            motivation=1,
            activity=2,
            maturity=3,
            stance=0,
        )
    )

    assert (
        profile.weakest_dimension
        == "Stance"
    )


def test_normalized_profile_helpers():

    profile = (
        NormalizedProfile(
            motivation_pct=75.0,
            activity_pct=25.0,
            maturity_pct=100.0,
            stance_pct=50.0,
        )
    )

    assert (
        profile.strongest_dimension
        == "Maturity"
    )

    assert (
        profile.weakest_dimension
        == "Activity"
    )


# --------------------------------------------------
# DISTANCE TESTS
# --------------------------------------------------

def test_profile_distance_exact_match():

    profile = (
        NormalizedProfile(
            motivation_pct=100.0,
            activity_pct=100.0,
            maturity_pct=100.0,
            stance_pct=100.0,
        )
    )

    target = {

        "motivation": 100,
        "activity": 100,
        "maturity": 100,
        "stance": 100,
    }

    assert (
        profile_distance(
            profile,
            target,
        )
        == 0
    )


def test_profile_distance_non_zero():

    profile = (
        NormalizedProfile(
            motivation_pct=100.0,
            activity_pct=50.0,
            maturity_pct=25.0,
            stance_pct=0.0,
        )
    )

    target = {

        "motivation": 0,
        "activity": 0,
        "maturity": 0,
        "stance": 0,
    }

    assert (
        profile_distance(
            profile,
            target,
        )
        == 175.0
    )


# --------------------------------------------------
# MATCH SCORES
# --------------------------------------------------

def test_match_score_exact_match():

    profile = (
        NormalizedProfile(
            motivation_pct=100.0,
            activity_pct=100.0,
            maturity_pct=100.0,
            stance_pct=100.0,
        )
    )

    target = {

        "motivation": 100,
        "activity": 100,
        "maturity": 100,
        "stance": 100,
    }

    assert (
        calculate_match_score(
            profile,
            target,
        )
        == 100.0
    )


def test_match_score_less_than_100():

    profile = (
        NormalizedProfile(
            motivation_pct=100.0,
            activity_pct=75.0,
            maturity_pct=100.0,
            stance_pct=75.0,
        )
    )

    target = {

        "motivation": 100,
        "activity": 100,
        "maturity": 100,
        "stance": 100,
    }

    score = (
        calculate_match_score(
            profile,
            target,
        )
    )

    assert score < 100.0


# --------------------------------------------------
# ARCHETYPE RANKING
# --------------------------------------------------

def test_rank_archetypes_returns_all():

    profile = (
        NormalizedProfile(
            motivation_pct=100.0,
            activity_pct=100.0,
            maturity_pct=100.0,
            stance_pct=100.0,
        )
    )

    matches = rank_archetypes(
        profile
    )

    assert (
        len(matches)
        == len(
            ArchetypeName
        )
    )


def test_rank_archetypes_sorted():

    profile = (
        NormalizedProfile(
            motivation_pct=100.0,
            activity_pct=100.0,
            maturity_pct=100.0,
            stance_pct=100.0,
        )
    )

    matches = rank_archetypes(
        profile
    )

    scores = [
        match.score
        for match in matches
    ]

    assert (
        scores
        ==
        sorted(
            scores,
            reverse=True,
        )
    )


# --------------------------------------------------
# PRIMARY / SECONDARY
# --------------------------------------------------

def test_primary_archetype():

    profile = (
        NormalizedProfile(
            motivation_pct=100.0,
            activity_pct=100.0,
            maturity_pct=100.0,
            stance_pct=100.0,
        )
    )

    match = (
        determine_primary_archetype(
            profile
        )
    )

    assert (
        match.archetype_name
        ==
        ArchetypeName.FIELD_STEWARD
    )


def test_secondary_archetype_exists():

    profile = (
        NormalizedProfile(
            motivation_pct=100.0,
            activity_pct=100.0,
            maturity_pct=100.0,
            stance_pct=100.0,
        )
    )

    match = (
        determine_secondary_archetype(
            profile
        )
    )

    assert (
        match is not None
    )


# --------------------------------------------------
# COMPLETE RESULT
# --------------------------------------------------

def test_generate_result():

    questions = (
        build_full_assessment_questions()
    )

    responses = {
        i: 1
        for i in range(
            len(questions)
        )
    }

    result = generate_result(
        responses,
        questions,
    )

    #
    # Archetype
    #

    assert (

        result.primary_archetype
        == ArchetypeName.FIELD_STEWARD

    )

    #
    # Profiles
    #

    assert (
        result.raw_profile.total_score
        == 12
    )

    assert (
        result.normalized_profile
        .motivation_pct
        == 100.0
    )

    #
    # Match score
    #

    assert (
        result.primary_match_score
        == 100.0
    )

    #
    # Secondary exists
    #

    assert (
        result.secondary_archetype
        is not None
    )


# --------------------------------------------------
# BACKWARD COMPATIBILITY
# --------------------------------------------------

def test_profile_alias():

    questions = (
        build_full_assessment_questions()
    )

    responses = {
        i: 1
        for i in range(
            len(questions)
        )
    }

    result = generate_result(
        responses,
        questions,
    )

    assert (
        result.profile
        ==
        result.raw_profile
    )


def test_archetype_name_alias():

    questions = (
        build_full_assessment_questions()
    )

    responses = {
        i: 1
        for i in range(
            len(questions)
        )
    }

    result = generate_result(
        responses,
        questions,
    )

    assert (
        result.archetype_name
        ==
        result.primary_archetype
    )