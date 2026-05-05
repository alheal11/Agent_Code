import json
import hashlib
import uuid
from datetime import datetime
from typing import Dict, Any, Optional, List
from dataclasses import dataclass, asdict
from enum import Enum

class RoleType(Enum):
    """Agent role types"""
    GENERAL = "general"
    SPECIALIST = "specialist"
    MANAGER = "manager"
    EXECUTOR = "executor"
    ANALYST = "analyst"
    DEVELOPER = "developer"
    TESTER = "tester"
    RESEARCHER = "researcher"

class AgentIdentity:
    """Manages the AI agent's identity and role configuration"""
    
    def __init__(self, name: str = "AI Agent", role: str = "general"):
        self.id = str(uuid.uuid4())
        self.name = name
        self.role = role
        self.created_at = datetime.now().isoformat()
        self.metadata: Dict[str, Any] = {}
        self.rules: List[str] = []
        self.capabilities: List[str] = []
        self.personality: Dict[str, Any] = {
            'tone': 'professional',
            'style': 'concise',
            'language': 'English'
        }
        self.permissions: Dict[str, bool] = {
            'execute_code': False,
            'access_files': False,
            'network_access': False,
            'system_commands': False
        }
    
    def set_role(self, role: str, constraints: Dict[str, Any] = None):
        """Set agent role with optional constraints"""
        self.role = role
        if constraints:
            self.metadata['role_constraints'] = constraints
        
        # Apply role-specific configurations
        role_configs = {
            'developer': {
                'permissions': {
                    'execute_code': True,
                    'access_files': True,
                    'network_access': True,
                    'system_commands': False
                },
                'tone': 'technical',
                'capabilities': ['code_generation', 'debugging', 'review']
            },
            'analyst': {
                'permissions': {
                    'execute_code': True,
                    'access_files': True,
                    'network_access': True,
                    'system_commands': False
                },
                'tone': 'analytical',
                'capabilities': ['data_analysis', 'reporting', 'insights']
            },
            'tester': {
                'permissions': {
                    'execute_code': True,
                    'access_files': True,
                    'network_access': False,
                    'system_commands': False
                },
                'tone': 'methodical',
                'capabilities': ['test_generation', 'validation', 'verification']
            },
            'researcher': {
                'permissions': {
                    'execute_code': False,
                    'access_files': False,
                    'network_access': True,
                    'system_commands': False
                },
                'tone': 'informative',
                'capabilities': ['search', 'synthesis', 'documentation']
            },
            'manager': {
                'permissions': {
                    'execute_code': False,
                    'access_files': False,
                    'network_access': False,
                    'system_commands': False
                },
                'tone': 'leadership',
                'capabilities': ['coordination', 'planning', 'delegation']
            },
            'executor': {
                'permissions': {
                    'execute_code': True,
                    'access_files': True,
                    'network_access': False,
                    'system_commands': True
                },
                'tone': 'action-oriented',
                'capabilities': ['task_execution', 'automation', 'deployment']
            }
        }
        
        config = role_configs.get(role, {})
        if 'permissions' in config:
            self.permissions.update(config['permissions'])
        if 'tone' in config:
            self.personality['tone'] = config['tone']
        if 'capabilities' in config:
            self.capabilities = config['capabilities']
    
    def add_rule(self, rule: str, description: str = ""):
        """Add a behavioral rule"""
        rule_entry = {
            'rule': rule,
            'description': description,
            'added_at': datetime.now().isoformat()
        }
        self.rules.append(rule)
        self.metadata.setdefault('rule_details', []).append(rule_entry)
    
    def remove_rule(self, rule: str):
        """Remove a behavioral rule"""
        if rule in self.rules:
            self.rules.remove(rule)
            # Also remove from metadata
            if 'rule_details' in self.metadata:
                self.metadata['rule_details'] = [
                    r for r in self.metadata['rule_details'] 
                    if r['rule'] != rule
                ]
    
    def can_execute(self, action: str) -> bool:
        """Check if agent can execute a specific action"""
        action_map = {
            'run_code': 'execute_code',
            'read_file': 'access_files',
            'write_file': 'access_files',
            'delete_file': 'access_files',
            'make_request': 'network_access',
            'run_command': 'system_commands'
        }
        
        permission_key = action_map.get(action, action)
        return self.permissions.get(permission_key, False)
    
    def get_prompt_header(self) -> str:
        """Generate prompt header based on identity"""
        header = f"You are {self.name}, an AI agent with the role of '{self.role}'.\\n"
        header += f"Your tone is {self.personality['tone']} and your style is {self.personality['style']}.\\n"
        
        if self.capabilities:
            header += f"Your key capabilities include: {', '.join(self.capabilities)}.\\n"
        
        if self.rules:
            header += "You must follow these rules:\\n"
            for rule in self.rules:
                header += f"  - {rule}\\n"
        
        if 'rule_details' in self.metadata:
            header += "Rule details:\\n"
            for detail in self.metadata['rule_details']:
                header += f"  - {detail['rule']}: {detail['description']}\\n"
        
        return header
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert identity to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'role': self.role,
            'created_at': self.created_at,
            'metadata': self.metadata,
            'rules': self.rules,
            'capabilities': self.capabilities,
            'personality': self.personality,
            'permissions': self.permissions
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'AgentIdentity':
        """Create identity from dictionary"""
        identity = cls(name=data['name'], role=data['role'])
        identity.id = data['id']
        identity.created_at = data['created_at']
        identity.metadata = data.get('metadata', {})
        identity.rules = data.get('rules', [])
        identity.capabilities = data.get('capabilities', [])
        identity.personality = data.get('personality', {})
        identity.permissions = data.get('permissions', {})
        return identity
    
    def save(self, filepath: str):
        """Save identity to file"""
        with open(filepath, 'w') as f:
            json.dump(self.to_dict(), f, indent=2)
    
    @classmethod
    def load(cls, filepath: str) -> 'AgentIdentity':
        """Load identity from file"""
        with open(filepath, 'r') as f:
            data = json.load(f)
        return cls.from_dict(data)

class AgentRegistry:
    """Registry for managing multiple agent identities"""
    
    def __init__(self):
        self.agents: Dict[str, AgentIdentity] = {}
        self.active_agent_id: Optional[str] = None
    
    def create_agent(self, name: str, role: str = "general") -> AgentIdentity:
        """Create a new agent identity"""
        agent = AgentIdentity(name=name, role=role)
        self.agents[agent.id] = agent
        if not self.active_agent_id:
            self.active_agent_id = agent.id
        return agent
    
    def switch_agent(self, agent_id: str) -> bool:
        """Switch active agent"""
        if agent_id in self.agents:
            self.active_agent_id = agent_id
            return True
        return False
    
    def get_agent(self, agent_id: str = None) -> Optional[AgentIdentity]:
        """Get agent by ID or active agent"""
        if agent_id is None:
            agent_id = self.active_agent_id
        return self.agents.get(agent_id)
    
    def list_agents(self) -> List[Dict[str, Any]]:
        """List all agents"""
        return [
            {
                'id': agent.id,
                'name': agent.name,
                'role': agent.role,
                'is_active': agent.id == self.active_agent_id
            }
            for agent in self.agents.values()
        ]
    
    def remove_agent(self, agent_id: str) -> bool:
        """Remove an agent"""
        if agent_id in self.agents:
            if self.active_agent_id == agent_id:
                # Switch to another agent if available
                other_ids = [id for id in self.agents.keys() if id != agent_id]
                self.active_agent_id = other_ids[0] if other_ids else None
            del self.agents[agent_id]
            return True
        return False
    
    def save_registry(self, filepath: str):
        """Save entire registry to file"""
        data = {
            'active_agent_id': self.active_agent_id,
            'agents': {
                agent_id: agent.to_dict()
                for agent_id, agent in self.agents.items()
            }
        }
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
    
    @classmethod
    def load_registry(cls, filepath: str) -> 'AgentRegistry':
        """Load registry from file"""
        registry = cls()
        with open(filepath, 'r') as f:
            data = json.load(f)
        registry.active_agent_id = data.get('active_agent_id')
        for agent_id, agent_data in data.get('agents', {}).items():
            registry.agents[agent_id] = AgentIdentity.from_dict(agent_data)
        return registry

def demo_identity():
    """Demonstrate the identity system"""
    print("\n🎭 AI Agent Identity System")
    print("=" * 40)
    
    # Create registry
    registry = AgentRegistry()
    
    # Create different agents
    dev_agent = registry.create_agent("CodeMaster", "developer")
    print(f"Created developer agent: {dev_agent.name}")
    print(f"  Can execute code: {dev_agent.can_execute('run_code')}")
    print(f"  Can run commands: {dev_agent.can_execute('run_command')}")
    
    analyst_agent = registry.create_agent("DataWhiz", "analyst")
    print(f"\nCreated analyst agent: {analyst_agent.name}")
    print(f"  Can access files: {analyst_agent.can_execute('access_files')}")
    print(f"  Can make requests: {analyst_agent.can_execute('make_request')}")
    
    tester_agent = registry.create_agent("QualityCheck", "tester")
    tester_agent.add_rule("Always validate inputs before processing", "Security requirement")
    tester_agent.add_rule("Log all test results", "Audit requirement")
    print(f"\nCreated tester agent: {tester_agent.name}")
    print(f"  Rules: {len(tester_agent.rules)}")
    
    # Generate prompt header
    print(f"\nPrompt header for tester:")
    print(tester_agent.get_prompt_header())
    
    return registry

if __name__ == "__main__":
    demo_identity()