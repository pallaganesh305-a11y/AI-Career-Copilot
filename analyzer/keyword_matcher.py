import re
from typing import Set, Dict

class KeywordMatcher:
    """
    Compares resume text against a Job Description to find overlapping keywords.
    """
    
    # Common English stop words to filter out when extracting keywords from Job Description
    STOP_WORDS: Set[str] = {
        "a", "about", "above", "after", "again", "against", "all", "am", "an", "and", "any", "are", "aren't", "as", "at",
        "be", "because", "been", "before", "being", "below", "between", "both", "but", "by", "can", "can't", "cannot",
        "could", "couldn't", "did", "didn't", "do", "does", "doesn't", "doing", "don't", "down", "during", "each", "few",
        "for", "from", "further", "had", "hadn't", "has", "hasn't", "have", "haven't", "having", "he", "he'd", "he'll",
        "he's", "her", "here", "here's", "hers", "herself", "him", "himself", "his", "how", "how's", "i", "i'd", "i'll",
        "i'm", "i've", "if", "in", "into", "is", "isn't", "it", "it's", "its", "itself", "let's", "me", "more", "most",
        "mustn't", "my", "myself", "no", "nor", "not", "of", "off", "on", "once", "only", "or", "other", "ought", "our",
        "ours", "ourselves", "out", "over", "own", "same", "shan't", "she", "she'd", "she'll", "she's", "should", "shouldn't",
        "so", "some", "such", "than", "that", "that's", "the", "their", "theirs", "them", "themselves", "then", "there",
        "there's", "these", "they", "they'd", "they'll", "they're", "they've", "this", "those", "through", "to", "too",
        "under", "until", "up", "very", "was", "wasn't", "we", "we'd", "we'll", "we're", "we've", "were", "weren't",
        "what", "what's", "when", "when's", "where", "where's", "which", "while", "who", "who's", "whom", "why", "why's",
        "with", "won't", "would", "wouldn't", "you", "you'd", "you'll", "you're", "you've", "your", "yours", "yourself",
        "yourselves", "job", "description", "requirements", "candidate", "role", "position", "work", "skills", "experience"
    }

    def _extract_keywords_from_jd(self, jd_text: str) -> Set[str]:
        """
        Extracts potential key phrases and nouns from the Job Description text.
        """
        if not jd_text:
            return set()
            
        # Clean text and split by non-alphanumeric characters except space, hyphen, and dots (like .net, system-design)
        raw_words = re.findall(r"\b[a-zA-Z\d\.\-\#]+\b", jd_text.lower())
        
        # Filter short words and stop words
        candidates = set()
        for word in raw_words:
            if len(word) > 2 and word not in self.STOP_WORDS:
                # Remove ending period if any (e.g. at end of sentence)
                clean_word = word.rstrip(".")
                if clean_word and clean_word not in self.STOP_WORDS:
                    candidates.add(clean_word)
                    
        return candidates

    def match(self, resume_text: str, jd_text: str) -> Dict[str, Set[str]]:
        """
        Compares keywords extracted from the JD against the resume text.
        
        Args:
            resume_text: Raw text extracted from the resume.
            jd_text: Raw text of the Job Description.
            
        Returns:
            Dict[str, Set[str]]: Keys "found" and "missing" mapping to sets of keywords.
        """
        if not jd_text or not resume_text:
            return {"found": set(), "missing": set()}
            
        jd_keywords = self._extract_keywords_from_jd(jd_text)
        resume_text_lower = resume_text.lower()
        
        found = set()
        missing = set()
        
        for kw in jd_keywords:
            # Safe boundary check
            escaped_kw = re.escape(kw)
            if not kw.isalnum():
                matched = escaped_kw in resume_text_lower
            else:
                pattern = rf"\b{escaped_kw}\b"
                matched = bool(re.search(pattern, resume_text_lower))
                
            if matched:
                found.add(kw)
            else:
                missing.add(kw)
                
        return {
            "found": found,
            "missing": missing
        }
