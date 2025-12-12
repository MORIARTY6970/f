#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
CLI View
Handles user interface interactions via command line
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from po_management.controllers.po_controller import PurchaseOrderController
from po_management.models.purchase_order import PurchaseOrder
from po_management.config.settings import STATUS_OPTIONS
from typing import Optional


class CLIView:
    """Command Line Interface for the Purchase Order Management System"""
    
    def __init__(self, controller: PurchaseOrderController):
        self.controller = controller
    
    def display_menu(self):
        """Display the main menu options"""
        print("\n" + "="*50)
        print("PURCHASE ORDER MANAGEMENT SYSTEM")
        print("="*50)
        print("1. Create New Purchase Order")
        print("2. View Purchase Order")
        print("3. View All Purchase Orders")
        print("4. Search Purchase Orders")
        print("5. Add Item to Purchase Order")
        print("6. Approve Purchase Order")
        print("7. Submit Purchase Order")
        print("8. Delete Purchase Order")
        print("9. Exit")
        print("="*50)
    
    def get_user_choice(self) -> str:
        """Get user choice from menu"""
        choice = input("Enter your choice (1-9): ").strip()
        return choice
    
    def create_new_po(self):
        """Create a new purchase order"""
        print("\n--- CREATE NEW PURCHASE ORDER ---")
        
        po_number = input("Enter PO Number: ").strip()
        if not po_number:
            print("PO Number is required!")
            return
        
        # Check if PO already exists
        existing_po = self.controller.get_purchase_order(po_number)
        if existing_po:
            print(f"PO {po_number} already exists!")
            return
        
        vendor_name = input("Enter Vendor Name: ").strip()
        vendor_address = input("Enter Vendor Address: ").strip()
        ship_to_address = input("Enter Ship To Address: ").strip()
        bill_to_address = input("Enter Bill To Address: ").strip()
        
        po = self.controller.create_purchase_order(
            po_number, vendor_name, vendor_address, 
            ship_to_address, bill_to_address
        )
        
        if self.controller.save_purchase_order(po):
            print(f"Purchase Order {po_number} created successfully!")
        else:
            print("Failed to create purchase order.")
    
    def view_po(self):
        """View a specific purchase order"""
        print("\n--- VIEW PURCHASE ORDER ---")
        po_number = input("Enter PO Number to view: ").strip()
        
        po = self.controller.get_purchase_order(po_number)
        if not po:
            print(f"Purchase Order {po_number} not found!")
            return
        
        self.display_purchase_order(po)
    
    def view_all_pos(self):
        """View all purchase orders"""
        print("\n--- ALL PURCHASE ORDERS ---")
        pos = self.controller.get_all_purchase_orders()
        
        if not pos:
            print("No purchase orders found.")
            return
        
        for po in pos:
            self.display_purchase_order_summary(po)
    
    def search_pos(self):
        """Search for purchase orders"""
        print("\n--- SEARCH PURCHASE ORDERS ---")
        print("Leave fields blank to skip filtering")
        
        status = input(f"Filter by Status {STATUS_OPTIONS} (or press Enter to skip): ").strip()
        if status and status not in STATUS_OPTIONS:
            print(f"Invalid status. Valid options: {STATUS_OPTIONS}")
            return
        
        vendor_name = input("Filter by Vendor Name (or press Enter to skip): ").strip()
        
        results = self.controller.search_purchase_orders(
            status=status if status else None,
            vendor_name=vendor_name if vendor_name else None
        )
        
        if not results:
            print("No matching purchase orders found.")
            return
        
        print(f"\nFound {len(results)} matching purchase order(s):")
        for po in results:
            self.display_purchase_order_summary(po)
    
    def add_item_to_po(self):
        """Add an item to a purchase order"""
        print("\n--- ADD ITEM TO PURCHASE ORDER ---")
        po_number = input("Enter PO Number: ").strip()
        
        po = self.controller.get_purchase_order(po_number)
        if not po:
            print(f"Purchase Order {po_number} not found!")
            return
        
        print(f"Current PO: {po_number} - {po.vendor_name} - Status: {po.status}")
        
        item_id = input("Enter Item ID: ").strip()
        description = input("Enter Description: ").strip()
        
        try:
            quantity = int(input("Enter Quantity: "))
            unit_price = float(input("Enter Unit Price: "))
        except ValueError:
            print("Invalid quantity or price!")
            return
        
        if self.controller.add_item_to_po(po, item_id, description, quantity, unit_price):
            if self.controller.save_purchase_order(po):
                print("Item added successfully!")
                self.display_purchase_order(po)
            else:
                print("Failed to save purchase order after adding item.")
        else:
            print("Failed to add item to purchase order.")
    
    def approve_po(self):
        """Approve a purchase order"""
        print("\n--- APPROVE PURCHASE ORDER ---")
        po_number = input("Enter PO Number: ").strip()
        
        po = self.controller.get_purchase_order(po_number)
        if not po:
            print(f"Purchase Order {po_number} not found!")
            return
        
        if po.status != 'Pending Approval':
            print(f"Cannot approve PO in status '{po.status}'. Only 'Pending Approval' POs can be approved.")
            return
        
        approver_name = input("Enter Approver Name: ").strip()
        if not approver_name:
            print("Approver name is required!")
            return
        
        if self.controller.approve_purchase_order(po, approver_name):
            print(f"Purchase Order {po_number} approved successfully!")
        else:
            print("Failed to approve purchase order.")
    
    def submit_po(self):
        """Submit a purchase order"""
        print("\n--- SUBMIT PURCHASE ORDER ---")
        po_number = input("Enter PO Number: ").strip()
        
        po = self.controller.get_purchase_order(po_number)
        if not po:
            print(f"Purchase Order {po_number} not found!")
            return
        
        if po.status != 'Approved':
            print(f"Cannot submit PO in status '{po.status}'. Only 'Approved' POs can be submitted.")
            return
        
        confirm = input(f"Confirm submission of PO {po_number}? (y/N): ").strip().lower()
        if confirm != 'y':
            print("Submission cancelled.")
            return
        
        if self.controller.submit_purchase_order(po):
            print(f"Purchase Order {po_number} submitted successfully!")
        else:
            print("Failed to submit purchase order.")
    
    def delete_po(self):
        """Delete a purchase order"""
        print("\n--- DELETE PURCHASE ORDER ---")
        po_number = input("Enter PO Number to delete: ").strip()
        
        po = self.controller.get_purchase_order(po_number)
        if not po:
            print(f"Purchase Order {po_number} not found!")
            return
        
        confirm = input(f"Confirm deletion of PO {po_number}? (y/N): ").strip().lower()
        if confirm != 'y':
            print("Deletion cancelled.")
            return
        
        if self.controller.delete_purchase_order(po_number):
            print(f"Purchase Order {po_number} deleted successfully!")
        else:
            print("Failed to delete purchase order.")
    
    def display_purchase_order_summary(self, po: PurchaseOrder):
        """Display a summary of a purchase order"""
        print(f"PO: {po.po_number} | Vendor: {po.vendor_name} | Status: {po.status} | Total: ${po.total_amount:.2f}")
    
    def display_purchase_order(self, po: PurchaseOrder):
        """Display detailed information about a purchase order"""
        print(f"\n--- PURCHASE ORDER DETAILS ---")
        print(f"PO Number: {po.po_number}")
        print(f"Vendor: {po.vendor_name}")
        print(f"Status: {po.status}")
        print(f"Created: {po.created_date.strftime('%Y-%m-%d %H:%M:%S')}")
        
        if po.approved_date:
            print(f"Approved: {po.approved_date.strftime('%Y-%m-%d %H:%M:%S')} by {po.approved_by}")
        
        if po.submitted_date:
            print(f"Submitted: {po.submitted_date.strftime('%Y-%m-%d %H:%M:%S')}")
        
        print(f"\nVendor Address: {po.vendor_address}")
        print(f"Ship To: {po.ship_to_address}")
        print(f"Bill To: {po.bill_to_address}")
        
        print(f"\nItems:")
        print(f"{'ID':<10} {'Description':<25} {'Qty':<5} {'Unit Price':<10} {'Total':<10}")
        print("-" * 70)
        for item in po.items:
            print(f"{item.item_id:<10} {item.description:<25} {item.quantity:<5} "
                  f"${item.unit_price:<9.2f} ${item.total_price:<9.2f}")
        
        print("-" * 70)
        print(f"{'TOTAL':>50} ${po.total_amount:>9.2f}")
    
    def run(self):
        """Run the main application loop"""
        while True:
            self.display_menu()
            choice = self.get_user_choice()
            
            if choice == '1':
                self.create_new_po()
            elif choice == '2':
                self.view_po()
            elif choice == '3':
                self.view_all_pos()
            elif choice == '4':
                self.search_pos()
            elif choice == '5':
                self.add_item_to_po()
            elif choice == '6':
                self.approve_po()
            elif choice == '7':
                self.submit_po()
            elif choice == '8':
                self.delete_po()
            elif choice == '9':
                print("Thank you for using the Purchase Order Management System!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 9.")
            
            input("\nPress Enter to continue...")