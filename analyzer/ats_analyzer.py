import re
from typing import Dict, List, Any
from analyzer.skill_extractor import SkillExtractor
from analyzer.keyword_matcher import KeywordMatcher

class ATSAnalyzer:
    """
    Evaluates resumes against Job Descriptions using rule-based algorithms to
    produce realistic ATS scores and recommendations.
    """

    def __init__(self, weights: Dict[str, float] = None) -> None:
        """
        Initializes the ATSAnalyzer with configurable weights.
        """
        # Default Weights per User requirements
        self.weights = weights or {
            "skills": 30.0,
            "keywords": 25.0,
            "experience": 15.0,
            "projects": 10.0,
            "education": 10.0,
            "formatting": 10.0
        }
        
        # Verify weight sum equals 100
        total_weight = sum(self.weights.values())
        if not (99.9 <= total_weight <= 100.1):
            raise ValueError(f"Weights must sum to 100. Current sum: {total_weight}")
            
        self.skill_extractor = SkillExtractor()
        self.keyword_matcher = KeywordMatcher()

    def analyze(self, resume_text: str, jd_text: str, resume_metadata: Dict[str, Any]) -> Dict[str, Any]:
        """
        Performs a full ATS analysis on the resume text relative to the job description.
        
        Args:
            resume_text: Extracted plain text from the resume.
            jd_text: Target Job Description text.
            resume_metadata: Dictionary with page count, character count, etc.
            
        Returns:
            Dict[str, Any]: Dictionary containing overall score, subscores, found/missing items, and suggestions.
        """
        # 1. Skill Analysis
        jd_skills = self.skill_extractor.extract(jd_text)
        resume_skills = self.skill_extractor.extract(resume_text)
        
        skills_found = jd_skills.intersection(resume_skills)
        skills_missing = jd_skills.difference(resume_skills)
        
        if jd_skills:
            skills_ratio = len(skills_found) / len(jd_skills)
        else:
            # Fallback if JD doesn't contain recognized vocabulary skills
            skills_ratio = 0.5
            
        skills_score = round(skills_ratio * self.weights["skills"], 2)

        # 2. Keyword Matcher
        kw_results = self.keyword_matcher.match(resume_text, jd_text)
        kw_found = kw_results["found"]
        kw_missing = kw_results["missing"]
        
        total_kw = len(kw_found) + len(kw_missing)
        if total_kw > 0:
            kw_ratio = len(kw_found) / total_kw
        else:
            kw_ratio = 0.5
            
        keyword_score = round(kw_ratio * self.weights["keywords"], 2)

        # 3. Experience Score (Max 15)
        # Scan for years of experience and structure
        exp_score_val = 0.0
        resume_text_lower = resume_text.lower()
        
        has_experience_section = any(x in resume_text_lower for x in ["experience", "work history", "employment", "professional background"])
        if has_experience_section:
            exp_score_val += 5.0
            
        # Check density of action verbs and timeline symbols (e.g. 2021, 2022, Present, years)
        time_indicators = len(re.findall(r"\b(20\d{{2}}|present|years|months)\b", resume_text_lower))
        if time_indicators >= 4:
            exp_score_val += 10.0
        elif time_indicators >= 2:
            exp_score_val += 5.0
            
        experience_score = round((exp_score_val / 15.0) * self.weights["experience"], 2)

        # 4. Projects Score (Max 10)
        proj_score_val = 0.0
        has_projects_section = any(x in resume_text_lower for x in ["projects", "personal projects", "portfolio", "development history"])
        if has_projects_section:
            proj_score_val += 5.0
        # Check for technical markers like repository links or technical terms
        has_links = any(x in resume_text_lower for x in ["github.com", "gitlab.com", "http", "www", "portfolio"])
        if has_links:
            proj_score_val += 5.0
        elif len(re.findall(r"\b(build|built|developed|designed|implemented)\b", resume_text_lower)) >= 3:
            proj_score_val += 3.0
            
        projects_score = round((proj_score_val / 10.0) * self.weights["projects"], 2)

        # 5. Education Score (Max 10)
        edu_score_val = 0.0
        has_edu_section = any(x in resume_text_lower for x in ["education", "academic", "university", "college", "degree"])
        if has_edu_section:
            edu_score_val += 5.0
        # Check for academic degree tags
        has_degrees = any(x in resume_text_lower for x in ["bachelor", "master", "b.s", "m.s", "btech", "mtech", "phd", "degree", "diploma", "gpa"])
        if has_degrees:
            edu_score_val += 5.0
            
        education_score = round((edu_score_val / 10.0) * self.weights["education"], 2)

        # 6. Formatting Score (Max 10)
        fmt_score_val = 10.0
        
        # Penalities for weird page counts (ideal is 1-2 pages)
        pages = resume_metadata.get("page_count", 1)
        if pages > 3:
            fmt_score_val -= 3.0  # Penalty for too long
        elif pages == 0:
            fmt_score_val -= 5.0
            
        # Penalities if structure lacks basic sections (experience + education + skills)
        sections = [has_experience_section, has_edu_section, len(resume_skills) > 0]
        missing_sections_count = sections.count(False)
        fmt_score_val -= (missing_sections_count * 2.0)
        
        # Word density check (too low or too high can indicate formatting issues)
        words = resume_metadata.get("word_count", 0)
        if words < 100:
            fmt_score_val -= 4.0
        elif words > 2000:
            fmt_score_val -= 2.0
            
        formatting_score = round((max(0.0, fmt_score_val) / 10.0) * self.weights["formatting"], 2)

        # Overall ATS Score (Sum of subscores)
        overall_score = round(
            skills_score + keyword_score + experience_score + projects_score + education_score + formatting_score, 
            2
        )
        # Force bounding
        overall_score = max(0.0, min(100.0, overall_score))

        # Recommendations Generation
        recommendations = []
        if len(skills_missing) > 0:
            recommendations.append(f"Add key missing skills from the job requirements: {', '.join(list(skills_missing)[:5])}.")
        if len(kw_missing) > 0:
            recommendations.append(f"Integrate important missing keywords: {', '.join(list(kw_missing)[:5])}.")
        if not has_experience_section:
            recommendations.append("Explicitly rename your professional history section to 'Professional Experience' or 'Work Experience' so ATS parsers recognize it.")
        if not has_projects_section:
            recommendations.append("Add a 'Projects' section containing links to online code repositories or active website URLs.")
        if not has_edu_section:
            recommendations.append("Include an 'Education' section outlining academic credentials.")
        if pages > 3:
            recommendations.append("Condense your resume down to 1-2 pages. Long resumes are often penalized by human recruiters and parsing engines.")
        if words < 200:
            recommendations.append("The resume content is too thin. Expand your descriptions of roles and projects with action verbs and specific metrics.")

        if not recommendations:
            recommendations.append("Excellent formatting and alignment! Consider tailoring minor phrasing to score even higher.")

        return {
            "overall_score": overall_score,
            "subscores": {
                "Skills Score": {"score": skills_score, "max": self.weights["skills"]},
                "Keyword Score": {"score": keyword_score, "max": self.weights["keywords"]},
                "Experience Score": {"score": experience_score, "max": self.weights["experience"]},
                "Projects Score": {"score": projects_score, "max": self.weights["projects"]},
                "Education Score": {"score": education_score, "max": self.weights["education"]},
                "Formatting Score": {"score": formatting_score, "max": self.weights["formatting"]}
            },
            "skills_found": skills_found,
            "skills_missing": skills_missing,
            "keywords_found": kw_found,
            "keywords_missing": kw_missing,
            "recommendations": recommendations
        }
