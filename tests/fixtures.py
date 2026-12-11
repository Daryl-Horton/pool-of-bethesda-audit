from models import (
    Option,
    Question,
)


def build_full_assessment_questions() -> list[Question]:
    """
    Mirrors the production assessment:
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
                    text=f"{dimension} question {index + 1}",
                    weight=1,
                    options=[
                        Option("No", 0),
                        Option("Yes", 1),
                    ],
                )
            )

    return questions
