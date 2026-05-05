from typing import Dict, Any, List, Optional, Callable
from abc import ABC, abstractmethod
import importlib
import inspect



class SkillManager:
    """Manages all agent skills"""
    
    def __init__(self):
        self.skills: Dict[str, Skill] = {}
        self.skill_categories: Dict[str, List[str]] = {}
    
    def register_skill(self, skill: Skill, category: str = 'general'):
        """Register a new skill"""
        self.skills[skill.name] = skill
        if category not in self.skill_categories:
            self.skill_categories[category] = []
        self.skill_categories[category].append(skill.name)
    
    def unregister_skill(self, skill_name: str):
        """Remove a skill"""
        if skill_name in self.skills:
            skill = self.skills.pop(skill_name)
            # Remove from categories
            for category, skills in self.skill_categories.items():
                if skill_name in skills:
                    skills.remove(skill_name)
    
    def execute_skill(self, skill_name: str, **kwargs) -> Any:
        """Execute a skill by name"""
        skill = self.skills.get(skill_name)
        if not skill:
            raise ValueError(f"Skill '{skill_name}' not found")
        
        if not skill.validate_input(**kwargs):
            raise ValueError(f"Invalid input for skill '{skill_name}'")
        
        return skill.execute(**kwargs)
    
    def get_skill(self, skill_name: str) -> Optional[Skill]:
        """Get a skill by name"""
        return self.skills.get(skill_name)
    
    def list_skills(self, category: str = None) -> List[Dict[str, Any]]:
        """List all available skills"""
        if category:
            skill_names = self.skill_categories.get(category, [])
        else:
            skill_names = list(self.skills.keys())
        
        skills_info = []
        for name in skill_names:
            skill = self.skills[name]
            info = skill.get_info()
            skills_info.append(info)
        return skills_info
    
    def search_skills(self, query: str) -> List[Dict[str, Any]]:
        """Search for skills matching query"""
        results = []
        for name, skill in self.skills.items():
            if query.lower() in name.lower() or query.lower() in skill.description.lower():
                results.append(skill.get_info())
        return results
    
    def load_skills_from_module(self, module_path: str, category: str = 'general'):
        """Dynamically load skills from a module"""
        try:
            module = importlib.import_module(module_path)
            for name, obj in inspect.getmembers(module):
                if inspect.isclass(obj) and issubclass(obj, Skill) and obj != Skill:
                    skill_instance = obj()
                    self.register_skill(skill_instance, category)
        except ImportError:
            print(f"Could not import module: {module_path}")

class AnalysisSkill(Skill):
    """Skill for data analysis"""
    
    def __init__(self):
        super().__init__('analysis', 'Analyzes data and provides insights')
    
    def execute(self, data: List[Any], operation: str = 'summary') -> Dict[str, Any]:
        if operation == 'summary':
            return {
                'count': len(data),
                'type': type(data).__name__,
                'sample': data[:5] if data else []
            }
        elif operation == 'count':
            return {'count': len(data)}
        else:
            return {'error': f'Unknown operation: {operation}'}
    
    def validate_input(self, **kwargs) -> bool:
        return 'data' in kwargs

class CalculationSkill(Skill):
    """Skill for mathematical calculations"""
    
    def __init__(self):
        super().__init__('calculation', 'Performs mathematical calculations')
    
    def execute(self, expression: str = None, numbers: List[float] = None, 
                operation: str = 'sum') -> float:
        if expression:
            try:
                # WARNING: eval is dangerous - use with caution
                result = eval(expression)
                return result
            except:
                return 0.0
        elif numbers:
            if operation == 'sum':
                return sum(numbers)
            elif operation == 'average':
                return sum(numbers) / len(numbers) if numbers else 0
            elif operation == 'max':
                return max(numbers) if numbers else 0
            elif operation == 'min':
                return min(numbers) if numbers else 0
        return 0.0
    
    def validate_input(self, **kwargs) -> bool:
        return 'expression' in kwargs or 'numbers' in kwargs

class TextProcessingSkill(Skill):
    """Skill for text processing"""
    
    def __init__(self):
        super().__init__('text_processing', 'Processes and analyzes text')
    
    def execute(self, text: str, operation: str = 'count') -> Dict[str, Any]:
        if operation == 'count':
            return {
                'words': len(text.split()),
                'characters': len(text),
                'lines': len(text.split('\\n'))
            }
        elif operation == 'summary':
            sentences = text.split('.')
            return {
                'summary': text[:100] + '...' if len(text) > 100 else text,
                'sentences': len([s for s in sentences if s.strip()]),
                'most_common_word': self._most_common_word(text)
            }
        elif operation == 'extract_keywords':
            return {'keywords': self._extract_keywords(text)}
        return {}
    
    def _most_common_word(self, text: str) -> str:
        words = text.lower().split()
        if not words:
            return ''
        from collections import Counter
        counter = Counter(words)
        return counter.most_common(1)[0][0]
    
    def _extract_keywords(self, text: str) -> List[str]:
        # Simple keyword extraction
        common_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for'}
        words = [w.lower() for w in text.split() if w.lower() not in common_words and len(w) > 3]
        from collections import Counter
        counter = Counter(words)
        return [word for word, count in counter.most_common(5)]
    
    def validate_input(self, **kwargs) -> bool:
        return 'text' in kwargs

class SearchSkill(Skill):
    """Skill for searching data"""
    
    def __init__(self):
        super().__init__('search', 'Searches through data collections')
    
    def execute(self, data: List[Dict], query: str, field: str = None) -> List[Dict]:
        results = []
        query_lower = query.lower()
        
        for item in data:
            if field:
                if field in item and query_lower in str(item[field]).lower():
                    results.append(item)
            else:
                # Search all fields
                for value in item.values():
                    if query_lower in str(value).lower():
                        results.append(item)
                        break
        return results
    
    def validate_input(self, **kwargs) -> bool:
        return 'data' in kwargs and 'query' in kwargs

def demo_skills():
    """Demonstrate the skill system"""
    manager = SkillManager()
    
    # Register built-in skills
    manager.register_skill(AnalysisSkill(), 'analytics')
    manager.register_skill(CalculationSkill(), 'math')
    manager.register_skill(TextProcessingSkill(), 'nlp')
    manager.register_skill(SearchSkill(), 'data')
    
    print("🤖 AI Skill Manager")
    print("=" * 50)
    
    # List skills
    print("\nAvailable skills:")
    for category, skills in manager.skill_categories.items():
        print(f"  {category}:")
        for skill in skills:
            print(f"    - {skill}")
    
    # Execute a calculation
    print("\n🧮 Calculation Demo:")
    result = manager.execute_skill('calculation', numbers=[1, 2, 3, 4, 5], operation='sum')
    print(f"  Sum of [1,2,3,4,5]: {result}")
    
    # Execute text processing
    print("\n📝 Text Processing Demo:")
    text = "This is a sample text for testing the AI agent skills."
    result = manager.execute_skill('text_processing', text=text, operation='count')
    print(f"  Word count: {result['words']}")
    
    return manager

if __name__ == "__main__":
    demo_skills()