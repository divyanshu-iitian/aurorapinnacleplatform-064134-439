# services/code_analysis_service.py

import logging
from core.engine import CodeEngine
from database.repository import CodeRepository
from utils.helpers import log_exception

class CodeAnalysisService:
    def __init__(self):
        self.engine = CodeEngine()
        self.repository = CodeRepository()
        self.logger = logging.getLogger(__name__)

    @log_exception
    def analyze_code(self, code_snippet, language):
        """
        Analyzes the given code snippet.

        Args:
            code_snippet (str): The code snippet to analyze.
            language (str): The programming language of the code.

        Returns:
            dict: A dictionary containing analysis results.
        """
        try:
            self.logger.info("Analyzing code snippet.")
            analysis_results = self.engine.analyze(code_snippet, language)
            self.repository.save_analysis(analysis_results)
            return analysis_results
        except Exception as e:
            self.logger.error(f"Error analyzing code snippet: {e}")
            raise

    @log_exception
    def improve_code(self, code_snippet, language):
        """
        Improves the given code snippet.

        Args:
            code_snippet (str): The code snippet to improve.
            language (str): The programming language of the code.

        Returns:
            str: The improved code snippet.
        """
        try:
            self.logger.info("Improving code snippet.")
            improved_code = self.engine.improve(code_snippet, language)
            self.repository.save_improvement(improved_code)
            return improved_code
        except Exception as e:
            self.logger.error(f"Error improving code snippet: {e}")
            raise

    @log_exception
    def get_analysis_history(self, code_id):
        """
        Retrieves the analysis history for the given code ID.

        Args:
            code_id (int): The ID of the code.

        Returns:
            list: A list of analysis history entries.
        """
        try:
            self.logger.info("Fetching analysis history.")
            history = self.repository.get_analysis_history(code_id)
            return history
        except Exception as e:
            self.logger.error(f"Error fetching analysis history: {e}")
            raise