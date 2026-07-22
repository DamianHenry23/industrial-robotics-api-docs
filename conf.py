import os
import sys

project = 'Industrial Robotics API Docs'
copyright = '2026, Technical Writing Portfolio'
author = 'Your Name'
release = '1.0.0'

# Enable Markdown support and OpenAPI rendering
extensions = [
    'myst_parser',
    'sphinxcontrib.openapi',
]

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store', 'venv']

# Clean, modern documentation theme
html_theme = 'furo'
html_static_path = ['_static']

