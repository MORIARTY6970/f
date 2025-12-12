#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Database Module
Handles storage and retrieval of purchase orders
"""

import json
import os
from typing import List, Optional
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from po_management.models.purchase_order import PurchaseOrder
from po_management.config.settings import DATABASE_PATH


class Database:
    """Manages storage and retrieval of purchase orders"""
    
    def __init__(self, db_path: str = DATABASE_PATH):
        self.db_path = db_path
        self.ensure_database_exists()
    
    def ensure_database_exists(self):
        """Ensure the database file exists"""
        if not os.path.exists(self.db_path):
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
            # Create an empty database file
            with open(self.db_path, 'w') as f:
                json.dump([], f)
    
    def save_purchase_order(self, po: PurchaseOrder) -> bool:
        """Save a purchase order to the database"""
        try:
            # Load existing data
            with open(self.db_path, 'r') as f:
                data = json.load(f)
            
            # Check if PO already exists
            existing_index = -1
            for i, existing_po in enumerate(data):
                if existing_po['po_number'] == po.po_number:
                    existing_index = i
                    break
            
            # Update or append the PO
            po_dict = po.to_dict()
            if existing_index >= 0:
                data[existing_index] = po_dict
            else:
                data.append(po_dict)
            
            # Save back to file
            with open(self.db_path, 'w') as f:
                json.dump(data, f, indent=2)
            
            return True
        except Exception as e:
            print(f"Error saving purchase order: {e}")
            return False
    
    def get_purchase_order(self, po_number: str) -> Optional[PurchaseOrder]:
        """Retrieve a purchase order by its number"""
        try:
            with open(self.db_path, 'r') as f:
                data = json.load(f)
            
            for po_data in data:
                if po_data['po_number'] == po_number:
                    return self._dict_to_purchase_order(po_data)
            
            return None
        except Exception as e:
            print(f"Error retrieving purchase order: {e}")
            return None
    
    def get_all_purchase_orders(self) -> List[PurchaseOrder]:
        """Retrieve all purchase orders"""
        try:
            with open(self.db_path, 'r') as f:
                data = json.load(f)
            
            result = []
            for po_data in data:
                result.append(self._dict_to_purchase_order(po_data))
            
            return result
        except Exception as e:
            print(f"Error retrieving purchase orders: {e}")
            return []
    
    def delete_purchase_order(self, po_number: str) -> bool:
        """Delete a purchase order by its number"""
        try:
            with open(self.db_path, 'r') as f:
                data = json.load(f)
            
            # Filter out the PO to delete
            data = [po for po in data if po['po_number'] != po_number]
            
            # Save back to file
            with open(self.db_path, 'w') as f:
                json.dump(data, f, indent=2)
            
            return True
        except Exception as e:
            print(f"Error deleting purchase order: {e}")
            return False
    
    def _dict_to_purchase_order(self, po_data: dict) -> PurchaseOrder:
        """Convert dictionary data back to a PurchaseOrder object"""
        # Create the purchase order
        po = PurchaseOrder(
            po_data['po_number'],
            po_data['vendor_name'],
            po_data['vendor_address'],
            po_data['ship_to_address'],
            po_data['bill_to_address']
        )
        
        # Set attributes that aren't in the constructor
        po.status = po_data['status']
        po.created_date = datetime.fromisoformat(po_data['created_date'])
        po.approved_date = datetime.fromisoformat(po_data['approved_date']) if po_data['approved_date'] else None
        po.approved_by = po_data['approved_by']
        po.submitted_date = datetime.fromisoformat(po_data['submitted_date']) if po_data['submitted_date'] else None
        po.total_amount = po_data['total_amount']
        
        # Add items
        for item_data in po_data['items']:
            from models.purchase_order import PurchaseOrderItem
            item = PurchaseOrderItem(
                item_data['item_id'],
                item_data['description'],
                item_data['quantity'],
                item_data['unit_price']
            )
            po.add_item(item)
        
        return po