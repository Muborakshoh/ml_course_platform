"""
pytest конфигурация для MLOps Academy
"""

import pytest
import sys
import os

# Добавляем backend в путь перед импортом
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))
