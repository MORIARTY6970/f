#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Initialization Script
Sets up the database and initial configuration
"""

import os
import sys
import inspect

# Get the current file's directory and add it to the path
currentdir = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))
parentdir = os.path.dirname(currentdir)
grandparentdir = os.path.dirname(parentdir)
sys.path.insert(0, grandparentdir)

from po_management.models.database import Database
from po_management.config.settings import DATABASE_PATH


def initialize_database():
    """Initialize the database"""
    print("Initializing database...")
    
    # Create the data directory if it doesn't exist
    data_dir = os.path.dirname(DATABASE_PATH)
    if not os.path.exists(data_dir):
        os.makedirs(data_dir, exist_ok=True)
        print(f"Created directory: {data_dir}")
    
    # Initialize the database
    db = Database()
    print("Database initialized successfully!")
    
    return True


def main():
    """Main function to run initialization"""
    try:
        initialize_database()
        print("Initialization completed successfully!")
    except Exception as e:
        print(f"Error during initialization: {e}")
        return False
    
    return True


if __name__ == "__main__":
    main()