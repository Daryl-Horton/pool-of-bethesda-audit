from models import (
    Archetype,
    ArchetypeName,
)


ARCHETYPES: dict[
    ArchetypeName,
    Archetype,
] = {

    # --------------------------------------------------
    # POOL DWELLER
    # --------------------------------------------------

    ArchetypeName.POOL_DWELLER:
        Archetype(

            name=ArchetypeName.POOL_DWELLER.value,

            diagnosis=(
                "You are currently in a state of spiritual maintenance. "
                "You are seeking a miracle of relief so that life can return "
                "to normal. While your faith remains active, it is primarily "
                "oriented toward receiving comfort rather than embracing "
                "commission."
            ),

            entropy=(
                "Your faith risks becoming maintenance-oriented rather than "
                "mission-oriented. Spiritual energy is directed toward relief "
                "from discomfort rather than growth through stewardship."
            ),

            metabolic_gap=(
                "The gap is between Consumption and Commission. "
                "You are receiving spiritual nourishment but may not yet be "
                "translating that nourishment into purposeful action."
            ),

            labors=[
                "Identify one area where you are spectating your faith and perform one concrete act of service this week.",
                "Replace one comfort-focused spiritual routine with one growth-focused practice.",
                "Identify one limitation and explore how God might use it as part of your testimony."
            ],

            strengths=[
                "Awareness of personal need.",
                "Willingness to seek God's help.",
                "Openness to spiritual care and encouragement."
            ],

            warnings=[
                "May prioritize comfort over calling.",
                "May become dependent on spiritual consumption.",
                "May delay action while waiting for circumstances to improve."
            ],

            next_stage=(
                ArchetypeName
                .WAITING_ROOM_RESIDENT
            ),

            target_profile={
                "motivation": 0,
                "activity": 0,
                "maturity": 0,
                "stance": 0,
            },
        ),

    # --------------------------------------------------
    # WAITING ROOM RESIDENT
    # --------------------------------------------------

    ArchetypeName.WAITING_ROOM_RESIDENT:
        Archetype(

            name=(
                ArchetypeName
                .WAITING_ROOM_RESIDENT
                .value
            ),

            diagnosis=(
                "You desire growth and transformation, but you remain in a "
                "holding pattern. Your faith has moved beyond simple relief "
                "seeking, yet hesitation and uncertainty limit forward "
                "movement."
            ),

            entropy=(
                "You are waiting for clarity, confirmation, or ideal "
                "conditions before moving forward. This creates a gap "
                "between intention and action."
            ),

            metabolic_gap=(
                "The gap is between Waiting and Working. "
                "The next stage of growth requires movement before certainty."
            ),

            labors=[
                "Perform one field-related labor today without waiting for additional confirmation.",
                "Activate an underutilized talent through a practical act of stewardship.",
                "Replace requests for signs with acts of faithful obedience."
            ],

            strengths=[
                "Strong desire for growth.",
                "Awareness that change is needed.",
                "Increasing sensitivity to purpose and calling."
            ],

            warnings=[
                "May overanalyze decisions.",
                "May wait for certainty that never arrives.",
                "May confuse preparation with obedience."
            ],

            next_stage=(
                ArchetypeName
                .WILDERNESS_SURVIVOR
            ),

            target_profile={
                "motivation": 100,
                "activity": 0,
                "maturity": 0,
                "stance": 0,
            },
        ),

    # --------------------------------------------------
    # WILDERNESS SURVIVOR
    # --------------------------------------------------

    ArchetypeName.WILDERNESS_SURVIVOR:
        Archetype(

            name=(
                ArchetypeName
                .WILDERNESS_SURVIVOR
                .value
            ),

            diagnosis=(
                "You have endured challenges and hardship that have refined "
                "your faith. Your focus is shifting away from outcomes and "
                "toward character, perseverance, and devotion."
            ),

            entropy=(
                "Most growth is occurring internally. Endurance is producing "
                "maturity, but the challenge now is transforming resilience "
                "into outward witness and service."
            ),

            metabolic_gap=(
                "The gap is between Survival and Witness. "
                "The lessons learned in the wilderness are ready to serve "
                "others."
            ),

            labors=[
                "Declare one truth about God's character regardless of your circumstances.",
                "Serve someone even while facing your own challenges.",
                "Transform one painful experience into a source of encouragement for another person."
            ],

            strengths=[
                "Deep resilience.",
                "Growing spiritual maturity.",
                "Capacity for empathy and compassion."
            ],

            warnings=[
                "May become isolated.",
                "May focus on endurance without engagement.",
                "May underestimate the value of personal testimony."
            ],

            next_stage=(
                ArchetypeName
                .FIELD_STEWARD
            ),

            target_profile={
                "motivation": 100,
                "activity": 33,
                "maturity": 100,
                "stance": 33,
            },
        ),

    # --------------------------------------------------
    # FIELD STEWARD
    # --------------------------------------------------

    ArchetypeName.FIELD_STEWARD:
        Archetype(

            name=(
                ArchetypeName
                .FIELD_STEWARD
                .value
            ),

            diagnosis=(
                "You are increasingly operating from stewardship rather than "
                "relief-seeking. Your faith is becoming integrated with your "
                "daily responsibilities, relationships, and calling."
            ),

            entropy=(
                "Growth is connected to assignment, responsibility, and "
                "service. Spiritual energy is being converted into practical "
                "stewardship."
            ),

            metabolic_gap=(
                "The next challenge is multiplication. "
                "Your growth is no longer measured primarily by what you "
                "receive but by what you faithfully steward and reproduce."
            ),

            labors=[
                "Accept one new responsibility within a current sphere of influence.",
                "Share your testimony with someone who may benefit from it.",
                "Transform a current limitation into a platform for service."
            ],

            strengths=[
                "Strong sense of responsibility.",
                "Alignment between belief and action.",
                "Commitment to stewardship and service."
            ],

            warnings=[
                "May become overextended.",
                "May neglect personal renewal.",
                "May assume others are ready for the same pace of growth."
            ],

            next_stage=None,

            target_profile={
                "motivation": 100,
                "activity": 100,
                "maturity": 100,
                "stance": 100,
            },
        ),
}