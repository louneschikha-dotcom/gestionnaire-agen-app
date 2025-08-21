"""
CV analysis using spaCy for NLP processing
"""

import logging
import spacy
from typing import Dict, List, Any
from core.text_processor import TextProcessor

logger = logging.getLogger(__name__)

class CVAnalyzer:
    """CV content analyzer using NLP"""
    
    def __init__(self):
        self.text_processor = TextProcessor()
        self.nlp_models = {}
        self.load_models()
    
    def load_models(self):
        """Load spaCy NLP models"""
        try:
            # Try to load English model
            self.nlp_models['en'] = spacy.load("en_core_web_sm")
            logger.info("Loaded English NLP model")
        except OSError:
            logger.warning("English model not found, using basic processing")
            self.nlp_models['en'] = None
        
        try:
            # Try to load French model
            self.nlp_models['fr'] = spacy.load("fr_core_news_sm")
            logger.info("Loaded French NLP model")
        except OSError:
            logger.warning("French model not found, using basic processing")
            self.nlp_models['fr'] = None
    
    def analyze_text(self, text: str, language: str = "en") -> Dict[str, Any]:
        """
        Analyze CV text and extract structured information
        
        Args:
            text: Raw CV text
            language: Language code ('en' or 'fr')
            
        Returns:
            Dictionary with extracted CV sections
        """
        if not text or not text.strip():
            return self.empty_result()
        
        # Clean the text first
        cleaned_text = self.text_processor.clean_text(text)
        
        # Extract basic information using text processing
        result = {
            'contact': self.analyze_contact_section(cleaned_text),
            'summary': self.analyze_summary_section(cleaned_text, language),
            'experience': self.analyze_experience_section(cleaned_text),
            'education': self.analyze_education_section(cleaned_text),
            'skills': self.analyze_skills_section(cleaned_text)
        }
        
        # Enhanced analysis with NLP if available
        if self.nlp_models.get(language):
            result = self.enhance_with_nlp(result, cleaned_text, language)
        
        return result
    
    def empty_result(self) -> Dict[str, Any]:
        """Return empty result structure"""
        return {
            'contact': {},
            'summary': '',
            'experience': [],
            'education': [],
            'skills': {'technical': [], 'soft': []}
        }
    
    def analyze_contact_section(self, text: str) -> Dict[str, str]:
        """Analyze contact information"""
        contact_info = self.text_processor.extract_contact_info(text)
        
        # Extract additional contact details
        lines = text.split('\n')[:10]  # Check first 10 lines
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # Look for address patterns
            if any(indicator in line.lower() for indicator in ['street', 'avenue', 'road', 'city', 'state', 'country']):
                if 'address' not in contact_info:
                    contact_info['address'] = line
            
            # Look for professional title (usually after name)
            if (contact_info.get('name') and 
                line != contact_info['name'] and
                len(line.split()) <= 6 and
                not any(contact in line for contact in ['@', 'http', 'phone', 'tel'])):
                if 'title' not in contact_info:
                    contact_info['title'] = line
        
        return contact_info
    
    def analyze_summary_section(self, text: str, language: str) -> str:
        """Analyze or generate summary section"""
        # Look for existing summary
        sections = self.text_processor.identify_sections(text)
        
        if sections.get('summary'):
            return ' '.join(sections['summary'])
        
        # Generate summary if not found
        return self.generate_summary(text, language)
    
    def generate_summary(self, text: str, language: str) -> str:
        """Generate professional summary based on CV content"""
        contact_info = self.text_processor.extract_contact_info(text)
        skills = self.text_processor.extract_skills(text)
        experience_entries = self.text_processor.extract_experience_entries(text)
        
        # Calculate years of experience
        years_experience = len(experience_entries)
        
        # Get primary skills
        top_skills = skills['technical'][:3] if skills['technical'] else []
        
        # Get title from contact info or infer from experience
        title = contact_info.get('title', 'Professional')
        if not title or title == 'Professional':
            if experience_entries:
                # Extract title from first experience
                first_exp = experience_entries[0].get('title_company', '')
                title_parts = first_exp.split(' at ')
                if title_parts:
                    title = title_parts[0].strip()
        
        # Generate summary based on language
        if language == 'fr':
            summary_parts = []
            summary_parts.append(f"{title} expérimenté")
            
            if years_experience > 0:
                summary_parts.append(f"avec {years_experience}+ ans d'expérience")
            
            if top_skills:
                skills_str = ', '.join(top_skills)
                summary_parts.append(f"spécialisé en {skills_str}")
            
            summary_parts.append("Passionné par l'innovation et l'excellence technique.")
            
            return ' '.join(summary_parts)
        
        else:  # English
            summary_parts = []
            summary_parts.append(f"Experienced {title}")
            
            if years_experience > 0:
                summary_parts.append(f"with {years_experience}+ years of experience")
            
            if top_skills:
                skills_str = ', '.join(top_skills)
                summary_parts.append(f"specializing in {skills_str}")
            
            summary_parts.append("Passionate about innovation and technical excellence.")
            
            return ' '.join(summary_parts)
    
    def analyze_experience_section(self, text: str) -> List[Dict[str, Any]]:
        """Analyze work experience section"""
        sections = self.text_processor.identify_sections(text)
        experience_text = '\n'.join(sections.get('experience', []))
        
        if not experience_text:
            # Look in the entire text for experience patterns
            experience_text = text
        
        raw_entries = self.text_processor.extract_experience_entries(experience_text)
        
        # Process and structure entries
        structured_entries = []
        for entry in raw_entries:
            structured_entry = self.structure_experience_entry(entry)
            if structured_entry:
                structured_entries.append(structured_entry)
        
        return structured_entries
    
    def structure_experience_entry(self, entry: Dict[str, Any]) -> Dict[str, Any]:
        """Structure a single experience entry"""
        title_company = entry.get('title_company', '')
        
        # Try to separate title and company
        title = ''
        company = ''
        
        if ' at ' in title_company:
            parts = title_company.split(' at ')
            title = parts[0].strip()
            company = parts[1].strip()
        elif ' - ' in title_company:
            parts = title_company.split(' - ')
            if len(parts) >= 2:
                title = parts[0].strip()
                company = parts[1].strip()
        else:
            # Use the entire string as title
            title = title_company
        
        return {
            'title': title,
            'company': company,
            'dates': entry.get('dates', ''),
            'responsibilities': entry.get('responsibilities', []),
            'location': ''  # Could be enhanced with location extraction
        }
    
    def analyze_education_section(self, text: str) -> List[Dict[str, Any]]:
        """Analyze education section"""
        sections = self.text_processor.identify_sections(text)
        education_text = '\n'.join(sections.get('education', []))
        
        if not education_text:
            # Look for education patterns in entire text
            education_text = text
        
        raw_entries = self.text_processor.extract_education_entries(education_text)
        
        # Process and structure entries
        structured_entries = []
        for entry in raw_entries:
            structured_entry = self.structure_education_entry(entry)
            if structured_entry:
                structured_entries.append(structured_entry)
        
        return structured_entries
    
    def structure_education_entry(self, entry: Dict[str, Any]) -> Dict[str, Any]:
        """Structure a single education entry"""
        degree_institution = entry.get('degree_institution', '')
        
        # Try to separate degree and institution
        degree = ''
        institution = ''
        
        if ' at ' in degree_institution:
            parts = degree_institution.split(' at ')
            degree = parts[0].strip()
            institution = parts[1].strip()
        elif ' - ' in degree_institution:
            parts = degree_institution.split(' - ')
            degree = parts[0].strip()
            institution = parts[1].strip() if len(parts) > 1 else ''
        else:
            degree = degree_institution
        
        return {
            'degree': degree,
            'institution': institution,
            'dates': entry.get('dates', ''),
            'details': entry.get('details', []),
            'location': ''  # Could be enhanced
        }
    
    def analyze_skills_section(self, text: str) -> Dict[str, List[str]]:
        """Analyze skills section"""
        sections = self.text_processor.identify_sections(text)
        skills_text = '\n'.join(sections.get('skills', []))
        
        if not skills_text:
            # Extract from entire text
            skills_text = text
        
        return self.text_processor.extract_skills(skills_text)
    
    def enhance_with_nlp(self, result: Dict[str, Any], text: str, language: str) -> Dict[str, Any]:
        """Enhance analysis using NLP model"""
        nlp = self.nlp_models.get(language)
        if not nlp:
            return result
        
        try:
            doc = nlp(text)
            
            # Extract named entities for better contact info
            for ent in doc.ents:
                if ent.label_ == "PERSON" and 'name' not in result['contact']:
                    result['contact']['name'] = ent.text
                elif ent.label_ in ["GPE", "LOC"] and 'address' not in result['contact']:
                    result['contact']['address'] = ent.text
                elif ent.label_ == "ORG":
                    # Could enhance company identification
                    pass
            
            # Improve summary generation with NLP insights
            if not result.get('summary'):
                result['summary'] = self.generate_nlp_summary(doc, language)
            
        except Exception as e:
            logger.warning(f"NLP enhancement failed: {e}")
        
        return result
    
    def generate_nlp_summary(self, doc, language: str) -> str:
        """Generate summary using NLP analysis"""
        # Extract key terms and skills
        key_terms = []
        
        for token in doc:
            if (token.pos_ in ["NOUN", "ADJ"] and 
                token.is_alpha and 
                len(token.text) > 3 and
                not token.is_stop):
                key_terms.append(token.lemma_.lower())
        
        # Get most frequent terms
        from collections import Counter
        common_terms = Counter(key_terms).most_common(5)
        
        if common_terms:
            terms = [term for term, count in common_terms]
            if language == 'fr':
                return f"Professionnel expérimenté avec expertise en {', '.join(terms[:3])}. Passionné par l'innovation et l'excellence."
            else:
                return f"Experienced professional with expertise in {', '.join(terms[:3])}. Passionate about innovation and excellence."
        
        # Fallback
        if language == 'fr':
            return "Professionnel expérimenté avec un parcours diversifié et une expertise technique solide."
        else:
            return "Experienced professional with diverse background and strong technical expertise."
