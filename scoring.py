from collections import defaultdict

from content import ARCHETYPES

from models import (
    ArchetypeMatch,
    AssessmentProfile,
    AssessmentResult,
    NormalizedProfile,
    Question,
)


# --------------------------------------------------
# VALIDATION
# --------------------------------------------------

VALID_DIMENSIONS = {
    "motivation",
    "activity",
    "maturity",
    "stance",
}


# --------------------------------------------------
# RAW PROFILE
# --------------------------------------------------

def calculate_profile(
    responses: dict[int, int],
    questions: list[Question],
) -> AssessmentProfile:
    """
    Calculate raw scores.
    """

    scores = {
        "motivation": 0,
        "activity": 0,
        "maturity": 0,
        "stance": 0,
    }

    if not responses:

        return AssessmentProfile(
            motivation=0,
            activity=0,
            maturity=0,
            stance=0,
        )

    for (
        question_index,
        response_value,
    ) in responses.items():

        if (
            question_index < 0
            or question_index >= len(questions)
        ):
            raise IndexError(
                f"Invalid question index: "
                f"{question_index}"
            )

        question = questions[
            question_index
        ]

        dimension = (
            question.dimension
            .strip()
            .lower()
        )

        if dimension not in VALID_DIMENSIONS:

            raise ValueError(
                f"Unknown dimension: "
                f"{dimension}"
            )

        if question.weight < 0:

            raise ValueError(
                f"Invalid weight in "
                f"{question.id}: "
                f"{question.weight}"
            )

        if response_value < 0:

            raise ValueError(
                f"Invalid response value: "
                f"{response_value}"
            )

        scores[dimension] += (
            response_value
            * question.weight
        )

    return AssessmentProfile(
        motivation=scores["motivation"],
        activity=scores["activity"],
        maturity=scores["maturity"],
        stance=scores["stance"],
    )


# --------------------------------------------------
# DIMENSION MAXIMUMS
# --------------------------------------------------

def calculate_dimension_maximums(
    questions: list[Question],
) -> dict[str, int]:
    """
    Calculate the maximum possible score
    per dimension from the question bank.
    """

    maximums = defaultdict(int)

    for question in questions:

        dimension = (
            question.dimension
            .strip()
            .lower()
        )

        max_option_value = max(
            option.value
            for option
            in question.options
        )

        maximums[dimension] += (
            max_option_value
            * question.weight
        )

    return dict(maximums)


# --------------------------------------------------
# NORMALIZATION
# --------------------------------------------------

def normalize_profile(
    raw_profile: AssessmentProfile,
    questions: list[Question],
) -> NormalizedProfile:
    """
    Convert raw scores into percentages.
    """

    maximums = (
        calculate_dimension_maximums(
            questions
        )
    )

    def pct(
        raw: int,
        maximum: int,
    ) -> float:

        if maximum <= 0:
            return 0.0

        return round(
            (raw / maximum) * 100,
            1,
        )

    return NormalizedProfile(

        motivation_pct=pct(
            raw_profile.motivation,
            maximums.get(
                "motivation",
                0,
            ),
        ),

        activity_pct=pct(
            raw_profile.activity,
            maximums.get(
                "activity",
                0,
            ),
        ),

        maturity_pct=pct(
            raw_profile.maturity,
            maximums.get(
                "maturity",
                0,
            ),
        ),

        stance_pct=pct(
            raw_profile.stance,
            maximums.get(
                "stance",
                0,
            ),
        ),
    )


# --------------------------------------------------
# PROFILE DISTANCE
# --------------------------------------------------

def profile_distance(
    profile: NormalizedProfile,
    target_profile: dict[str, int],
) -> float:
    """
    Lower distance = better fit.
    """

    return (

        abs(
            profile.motivation_pct
            - target_profile["motivation"]
        )

        +

        abs(
            profile.activity_pct
            - target_profile["activity"]
        )

        +

        abs(
            profile.maturity_pct
            - target_profile["maturity"]
        )

        +

        abs(
            profile.stance_pct
            - target_profile["stance"]
        )
    )


# --------------------------------------------------
# MATCH SCORE
# --------------------------------------------------

def calculate_match_score(
    profile: NormalizedProfile,
    target_profile: dict[str, int],
) -> float:
    """
    Convert distance to percentage.

    Maximum theoretical distance:
    4 dimensions * 100 = 400
    """

    distance = profile_distance(
        profile,
        target_profile,
    )

    max_distance = 400.0

    score = (
        (
            max_distance
            - distance
        )
        / max_distance
    ) * 100

    return round(
        max(
            score,
            0.0,
        ),
        1,
    )


# --------------------------------------------------
# ARCHETYPE RANKING
# --------------------------------------------------

def rank_archetypes(
    profile: NormalizedProfile,
) -> list[ArchetypeMatch]:
    """
    Rank archetypes from best fit
    to worst fit.
    """

    matches = []

    for (
        archetype_name,
        archetype,
    ) in ARCHETYPES.items():

        score = (
            calculate_match_score(
                profile,
                archetype.target_profile,
            )
        )

        matches.append(
            ArchetypeMatch(
                archetype_name=
                    archetype_name,

                score=score,
            )
        )

    matches.sort(
        key=lambda item:
            item.score,
        reverse=True,
    )

    return matches


# --------------------------------------------------
# PRIMARY MATCH
# --------------------------------------------------

def determine_primary_archetype(
    profile: NormalizedProfile,
) -> ArchetypeMatch:

    matches = rank_archetypes(
        profile
    )

    return matches[0]


# --------------------------------------------------
# SECONDARY MATCH
# --------------------------------------------------

def determine_secondary_archetype(
    profile: NormalizedProfile,
) -> ArchetypeMatch | None:

    matches = rank_archetypes(
        profile
    )

    if len(matches) < 2:

        return None

    return matches[1]


# --------------------------------------------------
# COMPLETE RESULT
# --------------------------------------------------

def generate_result(
    responses: dict[int, int],
    questions: list[Question],
) -> AssessmentResult:
    """
    Generate complete assessment result.
    """

    raw_profile = (
        calculate_profile(
            responses,
            questions,
        )
    )

    normalized_profile = (
        normalize_profile(
            raw_profile,
            questions,
        )
    )

    primary = (
        determine_primary_archetype(
            normalized_profile
        )
    )

    secondary = (
        determine_secondary_archetype(
            normalized_profile
        )
    )

    return AssessmentResult(

        raw_profile=
            raw_profile,

        normalized_profile=
            normalized_profile,

        primary_archetype=
            primary.archetype_name,

        primary_match_score=
            primary.score,

        secondary_archetype=(
            secondary.archetype_name
            if secondary
            else None
        ),

        secondary_match_score=(
            secondary.score
            if secondary
            else None
        ),
    )