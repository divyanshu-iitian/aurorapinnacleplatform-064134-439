"""
This module contains the engine logic for the AuroraPinnaclePlatform.
"""
from core.rag_engine import RAGEngine
from core.coder import Coder
from core.executo import Executo

class Engine:
    """
    The main engine class that orchestrates the system's operations.
    """
    def __init__(self):
        """
        Initialize the engine with necessary components.
        """
        self.rag_engine = RAGEngine()
        self.coder = Coder()
        self.executo = Executo()

    def analyze_project(self, project_path):
        """
        Analyze the project to understand its requirements and history.
        
        Args:
            project_path (str): The path to the project directory.
        
        Returns:
            dict: A dictionary containing project insights.
        """
        insights = self.rag_engine.refresh_index(project_path)
        return insights

    def generate_code(self, task_description, project_context):
        """
        Generate production-quality code based on the task description and project context.
        
        Args:
            task_description (str): Description of the task.
            project_context (dict): Context related to the project.
        
        Returns:
            str: Generated code.
        """
        context_block = self.rag_engine.build_context_block(task_description, project_context)
        code = self.coder.generate_code(context_block)
        return code

    def improve_code(self, code, feedback):
        """
        Improve the generated code based on feedback.
        
        Args:
            code (str): The original code.
            feedback (str): Feedback on the code.
        
        Returns:
            str: Improved code.
        """
        improved_code = self.coder.improve_code(code, feedback)
        return improved_code

    def write_code_to_file(self, code, file_path):
        """
        Write the generated code to a file.
        
        Args:
            code (str): The code to write.
            file_path (str): The path to the file where the code should be written.
        
        Returns:
            None.
        """
        self.coder.write_code_to_file(code, file_path)

    def execute_code(self, code):
        """
        Execute the generated code.
        
        Args:
            code (str): The code to execute.
        
        Returns:
            dict: Results of the code execution.
        """
        result = self.executo.execute_code(code)
        return result