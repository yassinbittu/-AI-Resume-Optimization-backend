def compare_resume_with_jd(
    resume_json: dict,
    jd_json: dict,
):
    # -------------------------
    # Resume Skills
    # -------------------------
    resume_skills = {
        skill.lower().strip()
        for skill in resume_json.get("skills", [])
    }

    # -------------------------
    # JD Required Skills
    # -------------------------
    jd_skills = {
        skill.lower().strip()
        for skill in jd_json.get("required_skills", [])
    }

    # -------------------------
    # Skill Comparison
    # -------------------------
    matched_skills = sorted(
        list(resume_skills & jd_skills)
    )

    missing_skills = sorted(
        list(jd_skills - resume_skills)
    )

    return {
        "education": {
            "editable": False,
            "message": "AI never edits education."
        },

        "experience": {
            "editable": False,
            "message": "AI never edits experience."
        },

        "skills": {
            "editable": True,
            "matched": matched_skills,
            "missing": missing_skills,
        },

        "projects": {
            "editable": True,
            "suggested": []
        },

        "certifications": {
            "editable": True,
            "suggested": []
        },

        "keywords": {
            "editable": True,
            "suggested": []
        },

        "summary": {
            "editable": True,
            "suggested": ""
        }
    }