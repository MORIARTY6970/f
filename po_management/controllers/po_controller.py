#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Purchase Order Controller
Handles business logic for purchase orders
"""

from typing import List, Optional
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from po_management.models.database import Database
from po_management.models.purchase_order import PurchaseOrder, PurchaseOrderItem
from po_management.config.settings import DEFAULT_TERMS


class PurchaseOrderController:
    """Handles all business logic related to purchase orders"""
    
    def __init__(self):
        self.database = Database()
    
    def create_purchase_order(self, po_number: str, vendor_name: str, vendor_address: str, 
                             ship_to_address: str, bill_to_address: str) -> PurchaseOrder:
        """Create a new purchase order"""
        po = PurchaseOrder(po_number, vendor_name, vendor_address, ship_to_address, bill_to_address)
        return po
    
    def add_item_to_po(self, po: PurchaseOrder, item_id: str, description: str, 
                       quantity: int, unit_price: float) -> bool:
        """Add an item to a purchase order"""
        try:
            item = PurchaseOrderItem(item_id, description, quantity, unit_price)
            po.add_item(item)
            return True
        except Exception as e:
            print(f"Error adding item to PO: {e}")
            return False
    
    def remove_item_from_po(self, po: PurchaseOrder, item_id: str) -> bool:
        """Remove an item from a purchase order"""
        try:
            po.remove_item(item_id)
            return True
        except Exception as e:
            print(f"Error removing item from PO: {e}")
            return False
    
    def approve_purchase_order(self, po: PurchaseOrder, approver_name: str) -> bool:
        """Approve a purchase order"""
        try:
            po.approve(approver_name)
            return self.save_purchase_order(po)
        except Exception as e:
            print(f"Error approving purchase order: {e}")
            return False
    
    def submit_purchase_order(self, po: PurchaseOrder) -> bool:
        """Submit a purchase order"""
        try:
            po.submit()
            return self.save_purchase_order(po)
        except Exception as e:
            print(f"Error submitting purchase order: {e}")
            return False
    
    def save_purchase_order(self, po: PurchaseOrder) -> bool:
        """Save a purchase order to the database"""
        return self.database.save_purchase_order(po)
    
    def get_purchase_order(self, po_number: str) -> Optional[PurchaseOrder]:
        """Retrieve a purchase order by its number"""
        return self.database.get_purchase_order(po_number)
    
    def get_all_purchase_orders(self) -> List[PurchaseOrder]:
        """Retrieve all purchase orders"""
        return self.database.get_all_purchase_orders()
    
    def delete_purchase_order(self, po_number: str) -> bool:
        """Delete a purchase order"""
        return self.database.delete_purchase_order(po_number)
    
    def search_purchase_orders(self, status: Optional[str] = None, 
                              vendor_name: Optional[str] = None) -> List[PurchaseOrder]:
        """Search purchase orders by criteria"""
        all_pos = self.get_all_purchase_orders()
        
        filtered_pos = []
        for po in all_pos:
            if status and po.status != status:
                continue
            if vendor_name and vendor_name.lower() not in po.vendor_name.lower():
                continue
            filtered_pos.append(po)
        
        return filtered_pos
    
    def close(self):
        """Close resources"""
        pass  # Currently no resources to close, but kept for consistency