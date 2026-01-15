"""
Wrapper script to run the Gmail to Sheets automation
This ensures the correct Python path and imports
"""
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Import and run main
from main import main

if __name__ == '__main__':
    main()
