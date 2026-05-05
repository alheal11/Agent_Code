import subprocess
import os
import sys
import json
import requests
from typing import List, Dict, Any, Optional
import glob

class AIToolsManager:
    """Centralized tool management system for AI agents"""
    
    def __init__(self):
        self.available_tools = {
            'file_operations': FileOperations(),
            'terminal': TerminalOperations(),
            'web_search': WebSearchOperations(),
            'api_client': APIClient(),
            'code_analyzer': CodeAnalyzer(),
            'data_processor': DataProcessor(),
            'system_monitor': SystemMonitor(),
            'email_sender': EmailSender(),
            'calendar': CalendarOps(),
            'database': DatabaseOps(),
        }
    
    def get_tool(self, tool_name: str):
        """Get a specific tool by name"""
        return self.available_tools.get(tool_name)
    
    def list_tools(self) -> List[str]:
        """List all available tools"""
        return list(self.available_tools.keys())
    
    def execute_tool(self, tool_name: str, **kwargs) -> Any:
        """Execute a tool with given parameters"""
        tool = self.available_tools.get(tool_name)
        if tool and hasattr(tool, 'execute'):
            return tool.execute(**kwargs)
        raise ValueError(f"Tool '{tool_name}' not found or has no execute method")

    def search_tools(self, query: str) -> List[str]:
        """Search for tools matching query"""
        return [name for name in self.available_tools.keys() if query.lower() in name.lower()]

class FileOperations:
    """File system operations"""
    
    def execute(self, operation: str, **kwargs) -> Any:
        operations = {
            'read': self.read_file,
            'write': self.write_file,
            'delete': self.delete_file,
            'create': self.create_file,
            'list': self.list_files,
            'copy': self.copy_file,
            'move': self.move_file,
        }
        func = operations.get(operation)
        if func:
            return func(**kwargs)
        raise ValueError(f"File operation '{operation}' not supported")
    
    def read_file(self, path: str) -> str:
        with open(path, 'r') as f:
            return f.read()
    
    def write_file(self, path: str, content: str) -> bool:
        with open(path, 'w') as f:
            f.write(content)
        return True
    
    def delete_file(self, path: str) -> bool:
        os.remove(path)
        return True
    
    def create_file(self, path: str, content: str = "") -> bool:
        with open(path, 'w') as f:
            f.write(content)
        return True
    
    def list_files(self, directory: str = ".", pattern: str = "**/*") -> List[str]:
        return glob.glob(os.path.join(directory, pattern))
    
    def copy_file(self, src: str, dst: str) -> bool:
        import shutil
        shutil.copy2(src, dst)
        return True
    
    def move_file(self, src: str, dst: str) -> bool:
        import shutil
        shutil.move(src, dst)
        return True

class TerminalOperations:
    """Terminal/shell operations"""
    
    def execute(self, command: str, **kwargs) -> Dict[str, Any]:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            cwd=kwargs.get('cwd', None)
        )
        return {
            'stdout': result.stdout,
            'stderr': result.stderr,
            'returncode': result.returncode,
            'success': result.returncode == 0
        }

class WebSearchOperations:
    """Web search operations"""
    
    def execute(self, query: str, **kwargs) -> List[Dict[str, str]]:
        # Mock search - replace with actual search API
        return [
            {'title': f'Search result for {query}', 'url': 'https://example.com', 'snippet': 'Mock result'}
        ]

class APIClient:
    """Generic API client"""
    
    def execute(self, method: str, url: str, **kwargs) -> Dict[str, Any]:
        response = requests.request(method, url, **kwargs)
        return {
            'status_code': response.status_code,
            'headers': dict(response.headers),
            'body': response.json() if response.headers.get('content-type', '').startswith('application/json') else response.text,
            'success': response.status_code < 400
        }

class CodeAnalyzer:
    """Code analysis tools"""
    
    def execute(self, operation: str, **kwargs) -> Any:
        operations = {
            'analyze': self.analyze_code,
            'lint': self.lint_code,
            'format': self.format_code,
        }
        func = operations.get(operation)
        if func:
            return func(**kwargs)
        raise ValueError(f"Code operation '{operation}' not supported")
    
    def analyze_code(self, code: str, language: str = "python") -> Dict[str, Any]:
        lines = code.split('\n')
        return {
            'lines': len(lines),
            'functions': len([l for l in lines if 'def ' in l or 'function ' in l]),
            'classes': len([l for l in lines if 'class ' in l]),
            'complexity': 'simple'
        }
    
    def lint_code(self, code: str) -> List[Dict[str, str]]:
        return []  # Mock lint results
    
    def format_code(self, code: str, language: str = "python") -> str:
        # Mock formatting
        return code

class DataProcessor:
    """Data processing operations"""
    
    def execute(self, operation: str, **kwargs) -> Any:
        operations = {
            'transform': self.transform_data,
            'filter': self.filter_data,
            'aggregate': self.aggregate_data,
        }
        func = operations.get(operation)
        if func:
            return func(**kwargs)
        raise ValueError(f"Data operation '{operation}' not supported")
    
    def transform_data(self, data: List[Dict], mapping: Dict) -> List[Dict]:
        return data  # Mock transform
    
    def filter_data(self, data: List[Dict], condition: Dict) -> List[Dict]:
        return data  # Mock filter
    
    def aggregate_data(self, data: List[Dict], group_by: str) -> Dict:
        return {}  # Mock aggregate

class SystemMonitor:
    """System monitoring tools"""
    
    def execute(self, metric: str, **kwargs) -> Any:
        if metric == 'cpu':
            return self.get_cpu_usage()
        elif metric == 'memory':
            return self.get_memory_usage()
        elif metric == 'disk':
            return self.get_disk_usage()
        return {}
    
    def get_cpu_usage(self) -> float:
        try:
            import psutil
            return psutil.cpu_percent()
        except:
            return 0.0
    
    def get_memory_usage(self) -> Dict[str, float]:
        try:
            import psutil
            mem = psutil.virtual_memory()
            return {
                'total': mem.total,
                'available': mem.available,
                'percent': mem.percent
            }
        except:
            return {'total': 0, 'available': 0, 'percent': 0}
    
    def get_disk_usage(self) -> Dict[str, float]:
        try:
            import psutil
            disk = psutil.disk_usage('/')
            return {
                'total': disk.total,
                'used': disk.used,
                'free': disk.free,
                'percent': disk.percent
            }
        except:
            return {'total': 0, 'used': 0, 'free': 0, 'percent': 0}

class EmailSender:
    """Email sending operations"""
    
    def execute(self, **kwargs) -> Dict[str, Any]:
        # Mock email sending
        return {
            'sent': True,
            'message_id': f"msg_{hash(str(kwargs)) % 1000000}"
        }

class CalendarOps:
    """Calendar operations"""
    
    def execute(self, operation: str, **kwargs) -> Any:
        return {'success': True, 'operation': operation}

class DatabaseOps:
    """Database operations"""
    
    def execute(self, operation: str, **kwargs) -> Any:
        operations = {
            'query': self.execute_query,
            'insert': self.execute_insert,
            'update': self.execute_update,
            'delete': self.execute_delete,
        }
        func = operations.get(operation)
        if func:
            return func(**kwargs)
        raise ValueError(f"Database operation '{operation}' not supported")
    
    def execute_query(self, query: str, params: tuple = ()) -> List[Dict]:
        return []  # Mock results
    
    def execute_insert(self, table: str, data: Dict) -> int:
        return 1  # Mock inserted ID
    
    def execute_update(self, table: str, data: Dict, where: Dict) -> int:
        return 1  # Mock rows affected
    
    def execute_delete(self, table: str, where: Dict) -> int:
        return 1  # Mock rows deleted

def main():
    """Demo tool operations"""
    tools = AIToolsManager()
    
    print("🤖 AI Tools Manager")
    print("=" * 40)
    print("Available tools:")
    for tool in tools.list_tools():
        print(f"  - {tool}")
    
    # Demo file operations
    print("\n📁 File Operations Demo:")
    files_ops = tools.get_tool('file_operations')
    if files_ops:
        files = files_ops.execute('list', directory='.', pattern='*.py')
        print(f"  Python files: {len(files)}")

if __name__ == "__main__":
    main()