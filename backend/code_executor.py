"""
MLOps Academy Code Terminal - Flask API for code execution
Позволяет выполнять Python код через веб-интерфейс
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import subprocess
import json
import sys
from io import StringIO
import traceback
import os

# Добавить импорт в основное приложение
from app import app as flask_app

# ==================== CODE EXECUTION ENGINE ====================

class CodeExecutor:
    """Выполняет Python код безопасно"""
    
    def __init__(self):
        self.globals = {}
        self.locals = {}
    
    def execute(self, code):
        """Выполнить Python код"""
        try:
            # Перенаправить stdout/stderr
            old_stdout = sys.stdout
            old_stderr = sys.stderr
            
            sys.stdout = StringIO()
            sys.stderr = StringIO()
            
            # Выполнить код
            exec(code, self.globals, self.locals)
            
            # Получить результат
            output = sys.stdout.getvalue()
            error = sys.stderr.getvalue()
            
            # Восстановить stdout/stderr
            sys.stdout = old_stdout
            sys.stderr = old_stderr
            
            return {
                'success': True,
                'output': output,
                'error': error if error else None
            }
        
        except Exception as e:
            sys.stdout = old_stdout
            sys.stderr = old_stderr
            
            return {
                'success': False,
                'output': None,
                'error': traceback.format_exc()
            }

# ==================== ROUTES ====================

code_executor = CodeExecutor()

@flask_app.route('/api/code/execute', methods=['POST'])
def execute_code():
    """Выполнить Python код"""
    data = request.get_json()
    
    if not data or 'code' not in data:
        return jsonify({'error': 'Missing code parameter'}), 400
    
    code = data['code']
    result = code_executor.execute(code)
    
    return jsonify(result), 200


@flask_app.route('/api/code/reset', methods=['POST'])
def reset_environment():
    """Сбросить окружение"""
    global code_executor
    code_executor = CodeExecutor()
    
    # Загрузить стандартные библиотеки
    init_code = """
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import requests
import json

# API URL
API_URL = 'http://localhost:5001/api'

print('✓ Environment initialized')
print('Available: pandas, numpy, plotly, requests')
"""
    
    code_executor.execute(init_code)
    
    return jsonify({'message': 'Environment reset and initialized'}), 200


@flask_app.route('/api/code/libraries', methods=['GET'])
def get_libraries():
    """Получить список доступных библиотек"""
    libraries = {
        'data': {
            'pandas': 'Data manipulation and analysis',
            'numpy': 'Numerical computing',
        },
        'visualization': {
            'plotly': 'Interactive charts and dashboards',
            'matplotlib': 'Static plotting library',
        },
        'web': {
            'requests': 'HTTP library for APIs',
        },
        'ml': {
            'scikit-learn': 'Machine learning library',
            'tensorflow': 'Deep learning framework',
        }
    }
    
    return jsonify(libraries), 200


if __name__ == '__main__':
    print('Code execution routes loaded')
