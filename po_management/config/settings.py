#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Configuration Settings
Application-wide settings and constants
"""

import os

# Database configuration
DATABASE_PATH = os.path.join(os.getcwd(), 'data', 'purchase_orders.json')

# Application settings
APP_NAME = "Purchase Order Management System"
VERSION = "1.0.0"

# Default terms and conditions
DEFAULT_TERMS = """
Terms and Conditions:
1. Payment terms: Net 30 days from invoice date
2. Delivery: As specified in individual purchase orders
3. Cancellation: Must be requested at least 48 hours before scheduled delivery
4. Returns: Subject to vendor approval and may incur restocking fees
5. Quality: All goods must meet specified quality standards
"""

# Status options
STATUS_OPTIONS = ['Draft', 'Pending Approval', 'Approved', 'Submitted', 'Rejected', 'Completed', 'Cancelled']