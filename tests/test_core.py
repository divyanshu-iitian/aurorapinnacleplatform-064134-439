# tests/test_core.py

import pytest
from core.engine import process_code, analyze_code
from core.evaluator import evaluate_code, meets_quality_threshold, get_improvement_suggestions

def test_process_code():
    code = """
    def add(a, b):
        return a + b
    """
    result = process_code(code)
    assert 'result' in result
    assert isinstance(result['result'], int)
    assert result['result'] == 5

def test_analyze_code():
    code = """
    def subtract(a, b):
        return a - b
    """
    result = analyze_code(code)
    assert 'syntax_errors' not in result
    assert result['function_name'] == 'subtract'
    assert result['parameters'] == ['a', 'b']

def test_evaluate_code():
    code = """
    def multiply(a, b):
        return a * b
    """
    score = evaluate_code(code)
    assert isinstance(score, int)
    assert 1 <= score <= 10

def test_meets_quality_threshold():
    code = """
    def divide(a, b):
        return a / b
    """
    meets_threshold = meets_quality_threshold(code, threshold=7)
    assert isinstance(meets_threshold, bool)

def test_get_improvement_suggestions():
    code = """
    def power(a, b):
        return a ** b
    """
    suggestions = get_improvement_suggestions(code)
    assert isinstance(suggestions, str)
    assert len(suggestions) > 0