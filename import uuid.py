import uuid
from datetime import datetime

class MenuItem:
    """Represents a single structural dish or item on the business menu."""
    def __init__(self, item_id, name, price, category):
        self.item_id = item_id
        self.name = name
        self.price = float(price)
        self.category = category

    def __repr__(self):
        return f"[{self.item_id}] {self.name} ({self.category}) - ${self.price:.2f}"


class Menu:
    """Manages the catalog of available items offered by the establishment."""
    def __init__(self):
        self.items = {}

    def add_item(self, item: MenuItem):
        self.items[item.item_id] = item

    def display_menu(self):
        print("\n" + "="*20 + " CURRENT MENU " + "="*20)
        categories = {}
        for item in self.items.values():
            categories.setdefault(item.category, []).append(item)
        
        for category, items in categories.items():
            print(f"\n--- {category.upper()} ---")
            for item in items:
                print(f"  {item.item_id:<6} {item.name:<25} ${item.price:>6.2f}")
        print("="*54)


class Order:
    """Encapsulates a specific customer's active transaction request state."""
    def __init__(self, table_number=None):
        self.order_id = str(uuid.uuid4())[:8].upper()  # Short pseudo-unique business hash
        self.table_number = table_number
        self.items_ordered = {}  # Format: {MenuItem: quantity}
        self.status = "Pending"  # Statuses: Pending, Paid, Cancelled
        self.timestamp = datetime.now()

    def add_item(self, item: MenuItem, quantity=1):
        if quantity <= 0:
            print("❌ Error: Quantity must be greater than zero.")
            return
        self.items_ordered[item] = self.items_ordered.get(item, 0) + quantity
        print(f"✅ Added {quantity}x '{item.name}' to Order #{self.order_id}")

    def calculate_subtotal(self):
        return sum(item.price * qty for item, qty in self.items_ordered.items())


class BillingSystem:
    """Applies real-world tax configurations and constructs printing layouts."""
    def __init__(self, tax_rate=0.08, tip_rate=0.10):
        self.tax_rate = tax_rate    # Default: 8% local business tax
        self.tip_rate = tip_rate    # Default: 10% standard service rate

    def generate_invoice(self, order: Order):
        if not order.items_ordered:
            return "❌ Cannot generate invoice: Order contains no items."
            
        subtotal = order.calculate_subtotal()
        tax = subtotal * self.tax_rate
        tip = subtotal * self.tip_rate
        grand_total = subtotal + tax + tip

        invoice_lines = [
            "\n" + "*"*45,
            f"{'OFFICIAL INVOICE':^45}",
            "*"*45,
            f"Order ID:    #{order.order_id}",
            f"Timestamp:   {order.timestamp.strftime('%Y-%m-%d %H:%M:%S')}",
            f"Table Ref:   {order.table_number if order.table_number else 'Takeout'}",
            "-"*45,
            f"{'Item Name':<25} {'Qty':<5} {'Total':>11}"
        ]

        for item, qty in order.items_ordered.items():
            item_total = item.price * qty
            invoice_lines.append(f"{item.name:<25} {qty:<5} ${item_total:>10.2f}")

        invoice_lines.extend([
            "-"*45,
            f"{'Subtotal:':<30} ${subtotal:>11.2f}",
            f"{'Tax (' + str(int(self.tax_rate*100)) + '%):':<30} ${tax:>11.2f}",
            f"{'Service Tip (' + str(int(self.tip_rate*100)) + '%):':<30} ${tip:>11.2f}",
            "-"*45,
            f"{'GRAND TOTAL:':<30} ${grand_total:>11.2f}",
            "*"*45 + "\n"
        ])
        
        return "\n".join(invoice_lines), grand_total


class LedgerHistory:
    """An immutable-style accounting log storing records of finalized data statements."""
    def __init__(self):
        self.transaction_records = {}

    def log_transaction(self, order_id, total_paid, summary_text):
        self.transaction_records[order_id] = {
            "timestamp": datetime.now(),
            "amount_settled": total_paid,
            "receipt_dump": summary_text
        }

    def print_history_summary(self):
        print("\n" + "█"*18 + " TRANSACTION LEDGER HISTORY " + "█"*18)
        if not self.transaction_records:
            print("  [Ledger is currently empty. No processed receipts recorded.]")
        else:
            total_revenue = 0.0
            for tx_id, data in self.transaction_records.items():
                print(f" 🗓️ [{data['timestamp'].strftime('%H:%M:%S')}] Tx #{tx_id} | Settled: ${data['amount_settled']:.2f}")
                total_revenue += data['amount_settled']
            print("-" * 64)
            print(f" 💰 TOTAL SYSTEM GROSS REVENUE: ${total_revenue:.2f}")
        print("█"*64)


# =====================================================================
# Main Simulation Lab Execution Setup
# =====================================================================
if __name__ == "__main__":
    # 1. Initialize core infrastructure objects
    business_menu = Menu()
    billing_unit = BillingSystem(tax_rate=0.08, tip_rate=0.12)
    audit_ledger = LedgerHistory()

    # 2. Populate business offerings catalog
    business_menu.add_item(MenuItem("M01", "Trident Cyber Burger", 14.99, "Entree"))
    business_menu.add_item(MenuItem("M02", "Quantum Fries", 4.50, "Sides"))
    business_menu.add_item(MenuItem("M03", "Cold Brew Espresso", 3.99, "Beverage"))
    business_menu.add_item(MenuItem("M04", "Matcha Lava Cake", 7.25, "Dessert"))

    # Display initial product ecosystem layout sheet
    business_menu.display_menu()

    print("\n🚀 Simulating Real-World Business Transaction Flow 🚀\n")

    # ---- TRANSACTION 1: Table 4 sits down and requests items ----
    print("👉 Scenario 1: Customer sits at Table 4 and submits a dinner order.")
    order_1 = Order(table_number=4)
    order_1.add_item(business_menu.items["M01"], quantity=2)  # 2 Burgers
    order_1.add_item(business_menu.items["M02"], quantity=1)  # 1 Fry
    order_1.add_item(business_menu.items["M03"], quantity=2)  # 2 Coffees

    # Generate billing matrices and finalize accounting steps
    invoice_text, total_settled = billing_unit.generate_invoice(order_1)
    print(invoice_text)
    
    order_1.status = "Paid"
    audit_ledger.log_transaction(order_1.order_id, total_settled, invoice_text)


    # ---- TRANSACTION 2: Fast Takeout Order ----
    print("\n👉 Scenario 2: Walk-in customer requests a single fast-takeout asset item.")
    order_2 = Order(table_number=None)  # Takeout
    order_2.add_item(business_menu.items["M04"], quantity=1)  # 1 Matcha Cake

    invoice_text_2, total_settled_2 = billing_unit.generate_invoice(order_2)
    print(invoice_text_2)
    
    order_2.status = "Paid"
    audit_ledger.log_transaction(order_2.order_id, total_settled_2, invoice_text_2)

    # 3. Print out audit compliance history
    audit_ledger.print_history_summary()