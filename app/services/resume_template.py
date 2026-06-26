def build_resume_data(
    resume_json,
    optimized_resume,
    industry,
    sub_industry,
):

    return {
        "industry": industry,
        "sub_industry": sub_industry,

        "name": resume_json.get(
            "name",
            ""
        ),

        "email": resume_json.get(
            "email",
            ""
        ),

        "phone": resume_json.get(
            "phone",
            ""
        ),

        "location": resume_json.get(
            "location",
            ""
        ),

        "links": resume_json.get(
            "links",
            []
        ),

        "summary": optimized_resume.get(
            "summary",
            resume_json.get(
                "summary",
                ""
            )
        ),

        "skills": optimized_resume.get(
            "skills",
            resume_json.get(
                "skills",
                []
            )
        ),

        "experience": resume_json.get(
            "experience",
            []
        ),

        "projects": optimized_resume.get(
            "projects",
            resume_json.get(
                "projects",
                []
            )
        ),

        "education": resume_json.get(
            "education",
            []
        ),

        "certifications": optimized_resume.get(
            "certifications",
            resume_json.get(
                "certifications",
                []
            )
        ),
    }