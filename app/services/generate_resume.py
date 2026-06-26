from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
)

from reportlab.lib.styles import getSampleStyleSheet
from uuid import uuid4

import os


def generate_resume_pdf(final_resume):

    os.makedirs(
        "uploads/resumes/optimized",
        exist_ok=True
    )

    file_name = (
        f"optimized_resume_{uuid4().hex}.pdf"
    )

    pdf_path = (
        f"uploads/resumes/optimized/{file_name}"
    )

    doc = SimpleDocTemplate(pdf_path)

    styles = getSampleStyleSheet()

    elements = []

    # ==========================
    # HEADER
    # ==========================

    elements.append(
        Paragraph(
            final_resume.get("name", ""),
            styles["Title"]
        )
    )

    location = final_resume.get(
        "location",
        ""
    )

    if location:
        elements.append(
            Paragraph(
                location,
                styles["Normal"]
            )
        )

    contact_line = (
        f"{final_resume.get('phone', '')} | "
        f"{final_resume.get('email', '')}"
    )

    elements.append(
        Paragraph(
            contact_line,
            styles["Normal"]
        )
    )

    # Links
    links = final_resume.get(
        "links",
        []
    )

    if links:

        links_text = " | ".join(
            [
                link.get("label", "")
                for link in links
                if link.get("url")
            ]
        )

        elements.append(
            Paragraph(
                links_text,
                styles["Normal"]
            )
        )

    elements.append(
        Spacer(1, 12)
    )

    # ==========================
    # SUMMARY
    # ==========================

    elements.append(
        Paragraph(
            "PROFESSIONAL SUMMARY",
            styles["Heading2"]
        )
    )

    elements.append(
        Paragraph(
            final_resume.get(
                "summary",
                ""
            ),
            styles["Normal"]
        )
    )

    elements.append(
        Spacer(1, 12)
    )

    # ==========================
    # SKILLS
    # ==========================

    elements.append(
        Paragraph(
            "TECHNICAL SKILLS",
            styles["Heading2"]
        )
    )

    skills_text = ", ".join(
        final_resume.get(
            "skills",
            []
        )
    )

    elements.append(
        Paragraph(
            skills_text,
            styles["Normal"]
        )
    )

    elements.append(
        Spacer(1, 12)
    )

    # ==========================
    # EXPERIENCE
    # ==========================

    elements.append(
        Paragraph(
            "EXPERIENCE",
            styles["Heading2"]
        )
    )

    for exp in final_resume.get(
        "experience",
        []
    ):

        company = exp.get(
            "company",
            ""
        )

        position = exp.get(
            "position",
            exp.get(
                "title",
                ""
            )
        )

        elements.append(
            Paragraph(
                f"{position} - {company}",
                styles["Heading3"]
            )
        )

        description = exp.get(
            "description",
            []
        )

        if isinstance(
            description,
            str
        ):
            description = [description]

        for point in description:

            elements.append(
                Paragraph(
                    f"• {point}",
                    styles["Normal"]
                )
            )

        elements.append(
            Spacer(1, 6)
        )

    elements.append(
        Spacer(1, 12)
    )

    # ==========================
    # PROJECTS
    # ==========================

    elements.append(
        Paragraph(
            "PROJECTS",
            styles["Heading2"]
        )
    )

    for project in final_resume.get(
        "projects",
        []
    ):

        elements.append(
            Paragraph(
                project.get(
                    "name",
                    ""
                ),
                styles["Heading3"]
            )
        )

        description = project.get(
            "description",
            []
        )

        if isinstance(
            description,
            str
        ):
            description = [description]

        for point in description:

            elements.append(
                Paragraph(
                    f"• {point}",
                    styles["Normal"]
                )
            )

        elements.append(
            Spacer(1, 6)
        )

    elements.append(
        Spacer(1, 12)
    )

    # ==========================
    # EDUCATION
    # ==========================

    elements.append(
        Paragraph(
            "EDUCATION",
            styles["Heading2"]
        )
    )

    for edu in final_resume.get(
        "education",
        []
    ):

        elements.append(
            Paragraph(
                edu.get(
                    "degree",
                    ""
                ),
                styles["Heading3"]
            )
        )

        elements.append(
            Paragraph(
                edu.get(
                    "institution",
                    ""
                ),
                styles["Normal"]
            )
        )

        elements.append(
            Paragraph(
                f"{edu.get('startDate', '')} - {edu.get('endDate', '')}",
                styles["Normal"]
            )
        )

        elements.append(
            Spacer(1, 6)
        )

    elements.append(
        Spacer(1, 12)
    )

    # ==========================
    # CERTIFICATIONS
    # ==========================

    certifications = final_resume.get(
        "certifications",
        []
    )

    if certifications:

        elements.append(
            Paragraph(
                "CERTIFICATIONS",
                styles["Heading2"]
            )
        )

        for cert in certifications:

            elements.append(
                Paragraph(
                    f"• {cert}",
                    styles["Normal"]
                )
            )

    doc.build(elements)

    print(
        "PDF Generated:",
        pdf_path
    )

    return pdf_path