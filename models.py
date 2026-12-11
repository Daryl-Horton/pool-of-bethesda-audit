from dataclasses import dataclass
from enum import StrEnum
from typing import Dict
from typing import List


# --------------------------------------------------
# ARCHETYPE ENUM
# --------------------------------------------------

class ArchetypeName(StrEnum):
    """
    Canonical archetype identifiers.
    """

    POOL_DWELLER = (
        "The Pool Dweller"
    )

    WAITING_ROOM_RESIDENT = (
        "The Waiting Room Resident"
    )

    WILDERNESS_SURVIVOR = (
        "The Wilderness Survivor"
    )

    FIELD_STEWARD = (
        "The Field Steward"
    )


# --------------------------------------------------
# QUESTION MODELS
# --------------------------------------------------

@dataclass(frozen=True)
class Option:
    """
    Selectable answer option.
    """

    label: str
    value: int


@dataclass(frozen=True)
class Question:
    """
    Assessment question.
    """

    id: str

    dimension: str

    text: str

    weight: int

    options: List[Option]


# --------------------------------------------------
# RAW SCORE PROFILE
# --------------------------------------------------

@dataclass(frozen=True)
class AssessmentProfile:
    """
    Raw dimension scores.
    """

    motivation: int

    activity: int

    maturity: int

    stance: int

    @property
    def total_score(self) -> int:

        return (
            self.motivation
            + self.activity
            + self.maturity
            + self.stance
        )

    def as_dict(self) -> Dict[str, int]:

        return {
            "Motivation": self.motivation,
            "Activity": self.activity,
            "Maturity": self.maturity,
            "Stance": self.stance,
        }

    @property
    def strongest_dimension(self) -> str:

        dimensions = {
            "Motivation": self.motivation,
            "Activity": self.activity,
            "Maturity": self.maturity,
            "Stance": self.stance,
        }

        return max(
            dimensions,
            key=dimensions.get,
        )

    @property
    def weakest_dimension(self) -> str:

        dimensions = {
            "Motivation": self.motivation,
            "Activity": self.activity,
            "Maturity": self.maturity,
            "Stance": self.stance,
        }

        return min(
            dimensions,
            key=dimensions.get,
        )


# --------------------------------------------------
# NORMALIZED PROFILE
# --------------------------------------------------

@dataclass(frozen=True)
class NormalizedProfile:
    """
    Dimension percentages (0–100).

    Independent of:
    - total question count
    - weighting strategy
    - future assessment versions
    """

    motivation_pct: float

    activity_pct: float

    maturity_pct: float

    stance_pct: float

    def as_dict(self) -> Dict[str, float]:

        return {
            "Motivation": self.motivation_pct,
            "Activity": self.activity_pct,
            "Maturity": self.maturity_pct,
            "Stance": self.stance_pct,
        }

    @property
    def overall_percentage(self) -> float:
        """
        Average normalized score across all dimensions.
        """

        return round(
            (
                self.motivation_pct
                + self.activity_pct
                + self.maturity_pct
                + self.stance_pct
            ) / 4,
            1,
        )

    @property
    def strongest_dimension(self) -> str:

        dimensions = {
            "Motivation": self.motivation_pct,
            "Activity": self.activity_pct,
            "Maturity": self.maturity_pct,
            "Stance": self.stance_pct,
        }

        return max(
            dimensions,
            key=dimensions.get,
        )

    @property
    def weakest_dimension(self) -> str:

        dimensions = {
            "Motivation": self.motivation_pct,
            "Activity": self.activity_pct,
            "Maturity": self.maturity_pct,
            "Stance": self.stance_pct,
        }

        return min(
            dimensions,
            key=dimensions.get,
        )


# --------------------------------------------------
# ARCHETYPE MODEL
# --------------------------------------------------

@dataclass(frozen=True)
class Archetype:
    """
    Complete archetype definition.
    """

    name: str

    diagnosis: str

    entropy: str

    metabolic_gap: str

    labors: List[str]

    strengths: List[str]

    warnings: List[str]

    next_stage: ArchetypeName | None

    target_profile: Dict[str, int]


# --------------------------------------------------
# ARCHETYPE MATCH
# --------------------------------------------------

@dataclass(frozen=True)
class ArchetypeMatch:
    """
    Ranked archetype similarity result.
    """

    archetype_name: ArchetypeName

    score: float


# --------------------------------------------------
# FINAL RESULT
# --------------------------------------------------

@dataclass(frozen=True)
class AssessmentResult:
    """
    Complete assessment result.

    Supports:
    - raw scores
    - normalized scores
    - primary archetype
    - secondary archetype
    """

    raw_profile: AssessmentProfile

    normalized_profile: NormalizedProfile

    primary_archetype: ArchetypeName

    primary_match_score: float

    secondary_archetype: (
        ArchetypeName | None
    )

    secondary_match_score: (
        float | None
    )

    @property
    def profile(
        self,
    ) -> AssessmentProfile:
        """
        Backward compatibility alias
        for legacy code.

        result.profile
        ->
        result.raw_profile
        """

        return self.raw_profile

    @property
    def archetype_name(
        self,
    ) -> ArchetypeName:
        """
        Backward compatibility alias.

        result.archetype_name
        ->
        result.primary_archetype
        """

        return (
            self.primary_archetype
        )

    @property
    def has_secondary_match(
        self,
    ) -> bool:

        return (
            self.secondary_archetype
            is not None
        )

    def as_dict(
        self,
    ) -> dict:

        return {

            "primary_archetype":
                self.primary_archetype.value,

            "primary_match_score":
                self.primary_match_score,

            "secondary_archetype":
                (
                    self.secondary_archetype.value
                    if self.secondary_archetype
                    else None
                ),

            "secondary_match_score":
                self.secondary_match_score,

            "overall_percentage":
                self.normalized_profile
                .overall_percentage,
        }