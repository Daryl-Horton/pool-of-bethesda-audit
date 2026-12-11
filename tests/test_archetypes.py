from content import ARCHETYPES

from models import (
    Archetype,
    ArchetypeName,
)


# --------------------------------------------------
# DATABASE INTEGRITY
# --------------------------------------------------

def test_archetype_database_not_empty():

    assert len(ARCHETYPES) > 0


def test_definition_count_matches_enum_count():

    assert (
        len(ARCHETYPES)
        ==
        len(ArchetypeName)
    )


def test_every_enum_has_definition():

    for archetype_name in ArchetypeName:

        assert (
            archetype_name
            in ARCHETYPES
        )


# --------------------------------------------------
# OBJECT VALIDATION
# --------------------------------------------------

def test_all_entries_are_archetypes():

    for archetype in ARCHETYPES.values():

        assert isinstance(
            archetype,
            Archetype,
        )


def test_no_required_fields_are_none():

    for archetype in ARCHETYPES.values():

        assert archetype.name is not None
        assert archetype.diagnosis is not None
        assert archetype.entropy is not None
        assert archetype.metabolic_gap is not None
        assert archetype.labors is not None
        assert archetype.strengths is not None
        assert archetype.warnings is not None
        assert archetype.target_profile is not None


# --------------------------------------------------
# NAME CONSISTENCY
# --------------------------------------------------

def test_archetype_name_matches_enum():

    for (
        archetype_name,
        archetype,
    ) in ARCHETYPES.items():

        assert (
            archetype.name
            ==
            archetype_name.value
        )


# --------------------------------------------------
# CONTENT QUALITY
# --------------------------------------------------

def test_diagnosis_has_content():

    for archetype in ARCHETYPES.values():

        assert (
            len(
                archetype.diagnosis
            )
            > 25
        )


def test_entropy_has_content():

    for archetype in ARCHETYPES.values():

        assert (
            len(
                archetype.entropy
            )
            > 25
        )


def test_metabolic_gap_has_content():

    for archetype in ARCHETYPES.values():

        assert (
            len(
                archetype.metabolic_gap
            )
            > 15
        )


# --------------------------------------------------
# STRENGTHS
# --------------------------------------------------

def test_strengths_exist():

    for archetype in ARCHETYPES.values():

        assert (
            len(
                archetype.strengths
            )
            == 3
        )


def test_strengths_are_unique():

    for archetype in ARCHETYPES.values():

        assert (
            len(
                archetype.strengths
            )
            ==
            len(
                set(
                    archetype.strengths
                )
            )
        )


def test_strengths_are_strings():

    for archetype in ARCHETYPES.values():

        for strength in (
            archetype.strengths
        ):

            assert isinstance(
                strength,
                str,
            )

            assert (
                strength.strip()
            )


# --------------------------------------------------
# WARNINGS
# --------------------------------------------------

def test_warnings_exist():

    for archetype in ARCHETYPES.values():

        assert (
            len(
                archetype.warnings
            )
            == 3
        )


def test_warnings_are_unique():

    for archetype in ARCHETYPES.values():

        assert (
            len(
                archetype.warnings
            )
            ==
            len(
                set(
                    archetype.warnings
                )
            )
        )


def test_warnings_are_strings():

    for archetype in ARCHETYPES.values():

        for warning in (
            archetype.warnings
        ):

            assert isinstance(
                warning,
                str,
            )

            assert (
                warning.strip()
            )


# --------------------------------------------------
# LABORS
# --------------------------------------------------

def test_labors_exist():

    for archetype in ARCHETYPES.values():

        assert (
            len(
                archetype.labors
            )
            == 3
        )


def test_labors_are_unique():

    for archetype in ARCHETYPES.values():

        assert (
            len(
                archetype.labors
            )
            ==
            len(
                set(
                    archetype.labors
                )
            )
        )


def test_labors_are_strings():

    for archetype in ARCHETYPES.values():

        for labor in (
            archetype.labors
        ):

            assert isinstance(
                labor,
                str,
            )

            assert (
                labor.strip()
            )


# --------------------------------------------------
# TARGET PROFILE STRUCTURE
# --------------------------------------------------

def test_target_profile_has_all_dimensions():

    required = {

        "motivation",
        "activity",
        "maturity",
        "stance",
    }

    for archetype in ARCHETYPES.values():

        assert (
            set(
                archetype.target_profile.keys()
            )
            ==
            required
        )


def test_target_profile_values_are_numeric():

    for archetype in ARCHETYPES.values():

        for value in (
            archetype.target_profile.values()
        ):

            assert isinstance(
                value,
                (
                    int,
                    float,
                ),
            )


# --------------------------------------------------
# NORMALIZED TARGETS
# --------------------------------------------------

def test_target_profile_values_in_range():

    for archetype in ARCHETYPES.values():

        for value in (
            archetype.target_profile.values()
        ):

            assert (
                0
                <= value
                <= 100
            )


def test_field_steward_target_profile():

    profile = ARCHETYPES[
        ArchetypeName.FIELD_STEWARD
    ].target_profile

    assert profile == {

        "motivation": 100,
        "activity": 100,
        "maturity": 100,
        "stance": 100,
    }


def test_pool_dweller_target_profile():

    profile = ARCHETYPES[
        ArchetypeName.POOL_DWELLER
    ].target_profile

    assert profile == {

        "motivation": 0,
        "activity": 0,
        "maturity": 0,
        "stance": 0,
    }


# --------------------------------------------------
# GROWTH PATHS
# --------------------------------------------------

def test_next_stage_types():

    for archetype in ARCHETYPES.values():

        if (
            archetype.next_stage
            is not None
        ):

            assert isinstance(
                archetype.next_stage,
                ArchetypeName,
            )


def test_progression_chain():

    assert (

        ARCHETYPES[
            ArchetypeName
            .POOL_DWELLER
        ].next_stage

        ==

        ArchetypeName
        .WAITING_ROOM_RESIDENT

    )

    assert (

        ARCHETYPES[
            ArchetypeName
            .WAITING_ROOM_RESIDENT
        ].next_stage

        ==

        ArchetypeName
        .WILDERNESS_SURVIVOR

    )

    assert (

        ARCHETYPES[
            ArchetypeName
            .WILDERNESS_SURVIVOR
        ].next_stage

        ==

        ArchetypeName
        .FIELD_STEWARD

    )


def test_field_steward_has_no_next_stage():

    assert (

        ARCHETYPES[
            ArchetypeName
            .FIELD_STEWARD
        ].next_stage

        is None

    )


# --------------------------------------------------
# TARGET PROFILE DIFFERENTIATION
# --------------------------------------------------

def test_target_profiles_are_unique():

    profiles = []

    for archetype in ARCHETYPES.values():

        profiles.append(

            tuple(
                archetype.target_profile.values()
            )

        )

    assert (
        len(profiles)
        ==
        len(
            set(
                profiles
            )
        )
    )


# --------------------------------------------------
# ENUM SAFETY
# --------------------------------------------------

def test_enum_values_unique():

    values = [

        member.value

        for member
        in ArchetypeName

    ]

    assert (
        len(values)
        ==
        len(
            set(values)
        )
    )