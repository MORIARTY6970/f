#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Purchase Order Management System
Main entry point for the application
"""

import sys
import os

# Add the current directory to the path so modules can be imported
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from controllers.po_controller import PurchaseOrderController
from views.cli_view import CLIView
from config.settings import DATABASE_PATH


def main():
    """Main entry point for the Purchase Order Management System"""
    
    print("Purchase Order Management System")
    print("=" * 40)
    
    # Initialize controller and view
    controller = PurchaseOrderController()
    view = CLIView(controller)
    
    # Run the main loop
    try:
        view.run()
    except KeyboardInterrupt:
        print("\nShutting down the system...")
        controller.close()
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()