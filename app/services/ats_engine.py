def calculate_ats_score(resume_json, jd_json):

    resume_text = " ".join(
        resume_json.get("skills", [])
    ).lower()

    jd_skills = jd_json.get(
        "required_skills",
        []
    )

    print("Resume Text:")
    print(resume_text)

    print("JD Skills:")
    print(jd_skills)

    matched = 0

    for skill in jd_skills:

        keywords = (
            skill.lower()
            .replace("(", "")
            .replace(")", "")
            .replace("/", " ")
            .replace(",", " ")
            .split()
        )

        print(f"\nChecking Skill: {skill}")
        print("Keywords:", keywords)

        if any(
            keyword in resume_text
            for keyword in keywords
            if len(keyword) > 2
        ):
            print("MATCHED")
            matched += 1
        else:
            print("NOT MATCHED")

    print("\nTotal Matched:", matched)

    total = len(jd_skills)

    if total == 0:
        return 0

    score = (matched / total) * 100

    print("ATS Score:", score)

    return round(score, 2)