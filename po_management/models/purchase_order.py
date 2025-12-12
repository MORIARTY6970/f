#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Purchase Order Model
Defines the structure and methods for managing purchase orders
"""

from datetime import datetime
from typing import List, Dict, Optional


class PurchaseOrderItem:
    """Represents a single item in a purchase order"""
    
    def __init__(self, item_id: str, description: str, quantity: int, unit_price: float):
        self.item_id = item_id
        self.description = description
        self.quantity = quantity
        self.unit_price = unit_price
        self.total_price = quantity * unit_price
    
    def to_dict(self) -> Dict:
        """Convert the item to a dictionary representation"""
        return {
            'item_id': self.item_id,
            'description': self.description,
            'quantity': self.quantity,
            'unit_price': self.unit_price,
            'total_price': self.total_price
        }


class PurchaseOrder:
    """Represents a purchase order with items, vendor info, etc."""
    
    def __init__(self, po_number: str, vendor_name: str, vendor_address: str, 
                 ship_to_address: str, bill_to_address: str):
        self.po_number = po_number
        self.vendor_name = vendor_name
        self.vendor_address = vendor_address
        self.ship_to_address = ship_to_address
        self.bill_to_address = bill_to_address
        self.items: List[PurchaseOrderItem] = []
        self.status = 'Draft'
        self.created_date = datetime.now()
        self.approved_date: Optional[datetime] = None
        self.approved_by: Optional[str] = None
        self.submitted_date: Optional[datetime] = None
        self.total_amount = 0.0
    
    def add_item(self, item: PurchaseOrderItem):
        """Add an item to the purchase order"""
        self.items.append(item)
        self._recalculate_total()
    
    def remove_item(self, item_id: str):
        """Remove an item from the purchase order by ID"""
        self.items = [item for item in self.items if item.item_id != item_id]
        self._recalculate_total()
    
    def _recalculate_total(self):
        """Recalculate the total amount of the purchase order"""
        self.total_amount = sum(item.total_price for item in self.items)
    
    def approve(self, approver_name: str):
        """Approve the purchase order"""
        self.status = 'Approved'
        self.approved_date = datetime.now()
        self.approved_by = approver_name
    
    def submit(self):
        """Submit the purchase order"""
        if self.status != 'Approved':
            raise ValueError("Cannot submit unapproved purchase order")
        self.status = 'Submitted'
        self.submitted_date = datetime.now()
    
    def to_dict(self) -> Dict:
        """Convert the purchase order to a dictionary representation"""
        return {
            'po_number': self.po_number,
            'vendor_name': self.vendor_name,
            'vendor_address': self.vendor_address,
            'ship_to_address': self.ship_to_address,
            'bill_to_address': self.bill_to_address,
            'status': self.status,
            'created_date': self.created_date.isoformat(),
            'approved_date': self.approved_date.isoformat() if self.approved_date else None,
            'approved_by': self.approved_by,
            'submitted_date': self.submitted_date.isoformat() if self.submitted_date else None,
            'items': [item.to_dict() for item in self.items],
            'total_amount': self.total_amount
        }