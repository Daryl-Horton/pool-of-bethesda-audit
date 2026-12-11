from datetime import date
from io import BytesIO
from pathlib import Path


from reportlab.lib import colors
from reportlab.lib.styles import (
    ParagraphStyle,
    getSampleStyleSheet,
)
from reportlab.lib.units import inch
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Image,
    Table,
    TableStyle,
)

from content import ARCHETYPES

from models import (
    Archetype,
    AssessmentResult,
)


def add_header_footer(canvas, doc):

    canvas.saveState()

    #
    # HEADER
    #

    canvas.setFont(
        "Helvetica-Bold",
        10,
    )

    canvas.drawString(
        doc.leftMargin,
        doc.height + doc.topMargin + 20,
        "Pool of Bethesda | Geography of the Soul Audit",
    )

    canvas.line(
        doc.leftMargin,
        doc.height + doc.topMargin + 15,
        doc.width + doc.leftMargin,
        doc.height + doc.topMargin + 15,
    )

    #
    # FOOTER
    #

    canvas.setFont(
        "Helvetica",
        9,
    )

    canvas.drawString(
        doc.leftMargin,
        20,
        "Pool of Bethesda | Daryl Horton",
    )

    canvas.drawRightString(
        doc.width + doc.leftMargin,
        20,
        f"Page {canvas.getPageNumber()}",
    )

    canvas.restoreState()


def generate_pdf(
    result: AssessmentResult,
    archetype: Archetype,
) -> BytesIO:
    """
    Generate the complete assessment report.
    """

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        leftMargin=0.75 * inch,
        rightMargin=0.75 * inch,
        topMargin=0.75 * inch,
        bottomMargin=0.75 * inch,
    )

    styles = getSampleStyleSheet()

    title_style = styles["Title"]

    section_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        textColor=colors.darkgreen,
        spaceAfter=8,
    )

    body_style = styles["BodyText"]

    story = []

    raw_profile = result.raw_profile
    profile = result.normalized_profile

    # --------------------------------------------------
    # COVER PAGE
    # --------------------------------------------------

    cover_image = (
        Path(__file__).parent
        / "assets"
        / "bethesda_cover.jpeg"
    )

    story.append(
        Image(
            str(cover_image),
            width=7 * inch,
            height=9.5 * inch,
        )
    )

    story.append(
        PageBreak()
    )

    story.append(
        Spacer(1, 6)
    )

    # --------------------------------------------------
    # ASSESSMENT SUMMARY
    # --------------------------------------------------

    story.append(
        Paragraph(
            "Assessment Summary & Profile Overview",
            section_style,
        )
    )

    summary_data = [

        [
            "Primary Archetype",
            result.primary_archetype.value,
        ],

        [
            "Primary Similarity",
            f"{result.primary_match_score:.1f}%",
        ],

        [
            "Overall Alignment",
            f"{profile.overall_percentage:.1f}%",
        ],
    ]

    if result.secondary_archetype:

        summary_data.extend([
            [
                "Secondary Archetype",
                result.secondary_archetype.value,
            ],
            [
                "Secondary Similarity",
                f"{result.secondary_match_score:.1f}%",
            ],
        ])

    summary_table = Table(
        summary_data,
        colWidths=[150, 250],
    )

    summary_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#1F365C")),
            ("TEXTCOLOR", (0, 0), (0, -1), colors.white),

            ("BACKGROUND", (1, 0), (1, -1), colors.whitesmoke),

            ("GRID", (0, 0), (-1, -1), 1, colors.grey),

            ("FONTNAME", (0, 0), (-1, -1), "Helvetica-Bold"),

            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ])
    )

    story.append(
        summary_table
    )

    story.append(
        Spacer(1, 30)
    )


    story.append(
        Paragraph(
            (
                "This report summarizes your current spiritual geography "
                "and identifies the archetypes that most closely align "
                "with your assessment profile."
            ),
            body_style,
        )
    )

    story.append(
        Spacer(1, 12)
    )

    story.append(
        Paragraph(
            (
                "A primary archetype reflects your strongest current "
                "alignment. A secondary archetype may reveal additional "
                "tendencies that influence your spiritual development."
            ),
            body_style,
        )
    )

    story.append(
        PageBreak()
    )

    # --------------------------------------------------
    # NORMALIZED PROFILE
    # --------------------------------------------------

    story.append(
        Paragraph(
            "Diagnostic Profile",
            section_style,
        )
    )

    profile_data = [
        ["Overall Alignment", f"{profile.overall_percentage:.1f}%"],
        ["Motivation", f"{profile.motivation_pct:.1f}%"],
        ["Activity", f"{profile.activity_pct:.1f}%"],
        ["Maturity", f"{profile.maturity_pct:.1f}%"],
        ["Stance", f"{profile.stance_pct:.1f}%"],
        ["Strongest Dimension", profile.strongest_dimension],
        ["Weakest Dimension", profile.weakest_dimension],
    ]

    profile_table = Table(
        profile_data,
        colWidths=[180, 180],
    )

    profile_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#1F365C")),
            ("TEXTCOLOR", (0, 0), (0, -1), colors.white),

            ("BACKGROUND", (1, 0), (1, -1), colors.whitesmoke),

            ("GRID", (0, 0), (-1, -1), 1, colors.grey),

            ("FONTNAME", (0, 0), (-1, -1), "Helvetica-Bold"),
        ])
    )

    story.append(
        profile_table
    )

    story.append(
        Spacer(1, 24)
    )

    story.append(
        Paragraph(
            (
                "Overall Profile Alignment measures how closely "
                "your current assessment profile aligns with your "
                "primary archetype. Higher percentages indicate "
                "greater consistency across the four dimensions "
                "of Motivation, Activity, Maturity, and Stance."
            ),
            body_style,
        )
    )

    story.append(
        Spacer(1, 16)
    )


    # --------------------------------------------------
    # PRIMARY ARCHETYPE
    # --------------------------------------------------

    story.append(
        Paragraph(
            "Your Primary Archetype",
            section_style,
        )
    )

    story.append(
        Paragraph(
            archetype.diagnosis,
            body_style,
        )
    )

    story.append(
        Spacer(1, 18)
    )

    story.append(
        Paragraph(
            "Spiritual Entropy Point",
            section_style,
        )
    )

    story.append(
        Paragraph(
            archetype.entropy,
            body_style,
        )
    )

    story.append(
        Spacer(1, 18)
    )

    story.append(
        Paragraph(
            "The Metabolic Gap",
            section_style,
        )
    )

    story.append(
        Paragraph(
            archetype.metabolic_gap,
            body_style,
        )
    )

    story.append(
        Spacer(1, 18)
    )

    # --------------------------------------------------
    # STRENGTHS
    # --------------------------------------------------

    story.append(
        Paragraph(
            "Current Strengths",
            section_style,
        )
    )

    for strength in archetype.strengths:

        story.append(
            Paragraph(
                strength,
                body_style,
            )
        )

        story.append(
            Spacer(1, 4)
        )


    # --------------------------------------------------
    # WARNINGS
    # --------------------------------------------------

    story.append(
        Paragraph(
            "Growth Watch Areas",
            section_style,
        )
    )

    for warning in archetype.warnings:

        story.append(
            Paragraph(
                warning,
                body_style,
            )
        )

        story.append(
            Spacer(1, 4)
        )

    story.append(
        PageBreak()
    )

    # --------------------------------------------------
    # LABORS
    # --------------------------------------------------

    story.append(
        Paragraph(
            "Your Three Immediate Labors",
            section_style,
        )
    )

    for labor in archetype.labors:

        story.append(
            Paragraph(
                f"- {labor}",
                body_style,
            )
        )


    # --------------------------------------------------
    # SECONDARY ARCHETYPE
    # --------------------------------------------------

    if result.secondary_archetype:

        secondary = ARCHETYPES[
            result.secondary_archetype
        ]

        story.append(
            Paragraph(
                "Additional Influence & Growth Opportunity",
                section_style,
            )
        )

        story.append(
            Paragraph(
                (
                    f"<b>{secondary.name}</b><br/>"
                    f"Similarity: "
                    f"{result.secondary_match_score:.1f}%"
                ),
                body_style,
            )
        )

        story.append(
            Spacer(1, 12)
        )

        story.append(
            Paragraph(
                (
                    secondary.diagnosis
                    +
                    "<br/><br/>"
                    +
                    "This archetype both influences "
                    "your current profile and represents "
                    "a significant future growth opportunity."
                ),
                body_style,
            )
        )

        story.append(
            Spacer(1, 18)
        )

    # --------------------------------------------------
    # GROWTH PATH
    # --------------------------------------------------

    story.append(
        Paragraph(
            "Your Next Horizon",
            section_style,
        )
    )

    story.append(
        Paragraph(
            (
                "The next horizon represents the set of characteristics "
                "that may offer the greatest opportunity for future growth "
                "and stewardship."
            ),
            body_style,
        )
    )

    story.append(
        Spacer(1, 12)
    )

    if archetype.next_stage:

        next_archetype = ARCHETYPES[
            archetype.next_stage
        ]

        story.append(
            Paragraph(
                (
                    f"<b>Next Growth Focus:</b><br/>"
                    f"{next_archetype.name}"
                ),
                body_style,
            )
        )

        story.append(
            Spacer(1, 12)
        )

        story.append(
            Paragraph(
                next_archetype.diagnosis,
                body_style,
            )
        )

    else:

        story.append(
            Paragraph(
                (
                    "You currently align most closely with the highest "
                    "defined archetype in this framework. Future growth "
                    "focuses on stewardship, multiplication, mentorship, "
                    "and legacy."
                ),
                body_style,
            )
        )

    story.append(
        Spacer(1, 24)
    )



    # --------------------------------------------------
    # CLOSING
    # --------------------------------------------------

    story.append(
        Paragraph(
            "Continue Your Journey",
            section_style,
        )
    )

    story.append(
        Paragraph(
            (
                "This assessment provides a snapshot of your current "
                "spiritual geography. Real growth is cultivated through "
                "consistent stewardship, faithful action, and intentional "
                "reflection."
            ),
            body_style,
        )
    )

    story.append(
        Spacer(1, 12)
    )

    story.append(
        Paragraph(
            (
                "For deeper study, explore "
                "Pool of Bethesda by D. Horton."
            ),
            body_style,
        )
    )

    # --------------------------------------------------
    # BUILD DOCUMENT
    # --------------------------------------------------

    document.build(
        story,
        onFirstPage=lambda canvas, doc: None,
        onLaterPages=add_header_footer,
    )

    buffer.seek(0)

    return buffer