# Purchase Order Management System

A comprehensive, legitimate Python-based application for managing purchase orders with a command-line interface. This system was created to replace a file that contained malicious code.

## Overview

This Purchase Order Management System provides a complete, safe solution for creating, tracking, and managing purchase orders. It features a modular architecture with separate components for data management, business logic, and user interface. This system was specifically created to provide a legitimate alternative to a file (PO.txt) that originally contained malicious code.

## Features

- Create new purchase orders with vendor information
- Add/remove items to purchase orders
- Track purchase order status (Draft, Pending Approval, Approved, Submitted, etc.)
- Approve purchase orders with authorization
- Submit purchase orders
- Search and filter purchase orders
- Complete audit trail with dates and approvers
- JSON-based storage for purchase order data

## Architecture

The system follows a Model-View-Controller (MVC) pattern:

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

## Requirements

- Python 3.7+
- Standard Python libraries (no external dependencies)

## Installation

1. Clone or download the repository
2. Navigate to the `po_management` directory
3. Run the application:

```bash
python main.py
```

The system will automatically create the necessary data directory and initialize the database.

## Usage

The application provides a menu-driven command-line interface:

1. **Create New Purchase Order**: Enter PO number, vendor details, and shipping/billing addresses
2. **View Purchase Order**: Display details of a specific purchase order
3. **View All Purchase Orders**: List all purchase orders in the system
4. **Search Purchase Orders**: Filter purchase orders by status or vendor name
5. **Add Item to Purchase Order**: Add items with descriptions, quantities, and prices
6. **Approve Purchase Order**: Change status to approved with approver name
7. **Submit Purchase Order**: Finalize and submit the purchase order
8. **Delete Purchase Order**: Remove a purchase order from the system

## Data Storage

All purchase orders are stored in JSON format in the `data/purchase_orders.json` file. The system handles serialization and deserialization automatically.

## Security

The system implements basic security measures:
- Input validation
- Confirmation prompts for destructive actions
- Access control through application logic

## Extending the System

The modular design allows for easy extension:

- Add new model classes to the `models/` directory
- Implement additional views (e.g., web interface) in the `views/` directory
- Extend business logic in the `controllers/` directory
- Add utility functions to the `utils/` directory

## License

This project is open-source and available under the MIT license.