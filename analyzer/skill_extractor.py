import re
from typing import Set

class SkillExtractor:
    """
    Extracts professional skills from text based on a predefined skill database.
    """
    
    # Predefined vocabulary of common technical and soft skills
    SKILL_VOCABULARY: Set[str] = {
        # Programming Languages
        "python", "javascript", "typescript", "golang", "java", "c++", "c#", "ruby", "rust", "php", "sql", "r", "swift", "kotlin", "html", "css",
        # Frameworks & Libraries
        "react", "angular", "vue", "next.js", "django", "flask", "fastapi", "spring boot", "express", "laravel", "rails", "node.js",
        "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch", "keras", "opencv",
        # Cloud & DevOps
        "aws", "azure", "gcp", "docker", "kubernetes", "terraform", "ansible", "jenkins", "git", "ci/cd", "linux", "nginx",
        # Databases & Cache
        "postgresql", "mysql", "mongodb", "redis", "elasticsearch", "dynamodb", "sqlite", "oracle",
        # Core Concepts & Architecture
        "rest api", "graphql", "microservices", "system design", "data structures", "algorithms", "agile", "scrum", "oop",
        # Data & AI
        "machine learning", "deep learning", "nlp", "computer vision", "data analysis", "big data", "spark", "hadoop", "bi", "tableau",
        # Soft Skills & Management
        "leadership", "project management", "communication", "problem solving", "teamwork", "critical thinking", "collaboration", "product management"
    }

    def __init__(self, custom_skills: Set[str] = None) -> None:
        """
        Initializes the SkillExtractor with default and optional custom skills.
        """
        self.skills_db = self.SKILL_VOCABULARY
        if custom_skills:
            self.skills_db = self.skills_db.union(custom_skills)

    def extract(self, text: str) -> Set[str]:
        """
        Extracts matched skills from the provided text string.
        
        Args:
            text: Raw document text to scan.
            
        Returns:
            Set[str]: A set of matched skills in lowercase format.
        """
        if not text:
            return set()
            
        found_skills = set()
        # Clean text for simple keyword checking (boundaries help match whole words/phrases)
        cleaned_text = text.lower()
        
        for skill in self.skills_db:
            # Escape skill for regex safety and look for word boundaries
            # Handle skills with special characters like C++, .NET, C#
            escaped_skill = re.escape(skill)
            
            # If skill contains special characters, do a simple substring check, otherwise match word boundaries
            if not skill.isalnum():
                if escaped_skill in cleaned_text:
                    found_skills.add(skill)
            else:
                pattern = rf"\b{escaped_skill}\b"
                if re.search(pattern, cleaned_text):
                    found_skills.add(skill)
                    
        return found_skills
