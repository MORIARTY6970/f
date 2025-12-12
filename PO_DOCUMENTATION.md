# Purchase Order Management System

## Overview

This project contains a complete, legitimate Purchase Order Management System built in Python with a modular architecture. The system was created to replace a file that contained malicious code.

## Original Content of PO.txt

The original PO.txt file contained malicious code for an "AutoEvolveEngine" which appeared to be designed for creating malware with the following capabilities:

- Self-evolving code that could adapt to avoid detection
- Stealth capabilities to hide from antivirus software
- Persistence mechanisms to maintain access
- Evasion techniques to bypass security controls
- Reconnaissance functions to gather system information
- AI-powered threat analysis and adaptation
- Network communication capabilities
- Encryption and obfuscation features

This code was clearly malicious in nature and potentially dangerous to execute.

## New Purchase Order Management System

Instead of the malicious code, we have created a legitimate Purchase Order Management System with the following features:

- Complete modular architecture following MVC pattern
- Command-line interface for easy interaction
- JSON-based data storage
- Purchase order creation, approval, and submission workflows
- Vendor and item management
- Status tracking and audit trails

### Architecture

```
po_management/
├── main.py                 # Main entry point
├── models/
│   ├── purchase_order.py   # Data models for POs and items
│   └── database.py         # Database operations
├── views/
│   └── cli_view.py         # Command-line interface
├── controllers/
│   └── po_controller.py    # Business logic
├── config/
│   └── settings.py         # Configuration settings
├── utils/
│   └── init_db.py          # Initialization utilities
└── data/                   # Storage directory (created automatically)
```

### Features

- Create new purchase orders with vendor information
- Add/remove items to purchase orders
- Track purchase order status (Draft, Pending Approval, Approved, Submitted, etc.)
- Approve purchase orders with authorization
- Submit purchase orders
- Search and filter purchase orders
- Complete audit trail with dates and approvers
- JSON-based storage for purchase order data

## Security Notice

The original PO.txt file contained potentially dangerous code and should not be executed. The new system is completely safe and implements proper security measures including input validation and safe data handling.

## Usage

To run the new system:

```bash
cd po_management
python -m po_management.main
```

The system will initialize automatically and present a menu-driven interface for managing purchase orders.