
from collections import deque
import time


# ==========================================
# 1. INITIALIZE DATA STRUCTURES
# ==========================================

products = {}           # Dictionary / Hash Map
product_codes = set()   # Set
orders = deque()        # Queue
history = []            # Stack
categories = {"Grocery": {}}  # Tree


# ==========================================
# 2. LINKED LIST
# ==========================================

class Node:

    def __init__(self, product_code):
        self.product_code = product_code
        self.next = None


class LinkedList:

    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, product_code):

        new_node = Node(product_code)

        if self.head is None:
            self.head = new_node
            self.tail = new_node

        else:
            self.tail.next = new_node
            self.tail = new_node

    def display(self):

        if self.head is None:
            print("Linked List is empty.")
            return

        current = self.head

        print("HEAD", end="")

        while current is not None:

            product = products.get(current.product_code)

            if product:
                print(" ->", product["name"], end="")

            current = current.next

        print(" -> None")


# ==========================================
# 3. INPUT VALIDATION
# ==========================================

def read_positive_integer(message):

    while True:

        try:
            number = int(input(message))

            if number <= 0:
                print("Enter a positive number.")
            else:
                return number

        except ValueError:
            print("Please enter a valid integer.")


# ==========================================
# 4. ADD PRODUCT
# ==========================================

def add_product():

    print("\n--- ADD PRODUCT ---")

    code = input("Enter Product Code: ").strip().upper()
    name = input("Enter Product Name: ").strip()
    quantity = input("Enter Quantity: ").strip()
    category = input("Enter Category: ").strip().title()

    if not code or not name or not category:
        print("Fields cannot be blank.")
        return

    if code in product_codes:
        print("Duplicate Product Code!")
        return

    try:
        quantity = int(quantity)

        if quantity < 0:
            print("Quantity cannot be negative.")
            return

    except ValueError:
        print("Invalid Quantity.")
        return

    products[code] = {
        "name": name,
        "quantity": quantity,
        "category": category
    }

    product_codes.add(code)

    categories["Grocery"].setdefault(category, []).append(code)

    print("Product Added Successfully!")


# ==========================================
# 5. DISPLAY PRODUCTS
# ==========================================

def display_products():

    print("\n--- ALL PRODUCTS ---")

    if not products:
        print("No Products Available.")
        return

    for code, details in products.items():

        print(
            code,
            "|", details["name"],
            "| Quantity:", details["quantity"],
            "| Category:", details["category"]
        )


# ==========================================
# 6. SEARCH PRODUCT
# ==========================================

def search_product():

    print("\n--- SEARCH PRODUCT ---")

    code = input("Enter Product Code: ").strip().upper()

    product = products.get(code)

    if product is None:
        print("Product Not Found.")
        return

    print("Product Code:", code)
    print("Product Name:", product["name"])
    print("Quantity:", product["quantity"])
    print("Category:", product["category"])

    # Stack: save successful search
    history.append(code)


# ==========================================
# 7. ADD CUSTOMER ORDER
# ==========================================

def add_order():

    print("\n--- ADD CUSTOMER ORDER ---")

    code = input("Enter Product Code: ").strip().upper()

    if code not in products:
        print("Product Not Found.")
        return

    quantity = read_positive_integer("Enter Order Quantity: ")

    if quantity > products[code]["quantity"]:
        print("Insufficient Stock.")
        return

    order = {
        "code": code,
        "quantity": quantity
    }

    # Queue: add order at the end
    orders.append(order)

    print("Order Added Successfully!")


# ==========================================
# 8. PROCESS ORDER
# ==========================================

def process_order():

    print("\n--- PROCESS ORDER ---")

    if not orders:
        print("No Pending Orders.")
        return

    # FIFO: remove oldest order
    order = orders.popleft()

    code = order["code"]
    quantity = order["quantity"]

    product = products[code]

    if product["quantity"] >= quantity:

        product["quantity"] -= quantity

        print("Order Processed Successfully!")
        print("Product:", product["name"])
        print("Ordered Quantity:", quantity)
        print("Remaining Stock:", product["quantity"])

    else:
        print("Order Failed: Insufficient Stock.")

    print("Pending Orders:", len(orders))


# ==========================================
# 9. VIEW PENDING ORDERS
# ==========================================

def view_orders():

    print("\n--- PENDING ORDERS ---")

    if not orders:
        print("No Pending Orders.")
        return

    for number, order in enumerate(orders, start=1):

        product = products[order["code"]]

        print(
            number,
            product["name"],
            "| Quantity:", order["quantity"]
        )


# ==========================================
# 10. VIEW SEARCH HISTORY
# ==========================================

def view_history():

    print("\n--- SEARCH HISTORY ---")

    if not history:
        print("Search History is Empty.")
        return

    for code in reversed(history):

        product = products.get(code)

        if product:
            print(code, "-", product["name"])


# ==========================================
# 11. PREVIOUS PRODUCT
# ==========================================

def previous_product():

    print("\n--- PREVIOUS PRODUCT ---")

    if len(history) < 2:
        print("No Previous Product Available.")
        return

    history.pop()

    previous_code = history[-1]

    product = products.get(previous_code)

    if product:
        print("Previous Product:", product["name"])


# ==========================================
# 12. DISPLAY LINKED LIST
# ==========================================

def display_linked_list():

    print("\n--- LINKED LIST ---")

    linked_list = LinkedList()

    for code in products:
        linked_list.append(code)

    linked_list.display()


# ==========================================
# 13. DISPLAY CATEGORY TREE
# ==========================================

def display_categories():

    print("\n--- CATEGORY TREE ---")

    if not categories["Grocery"]:
        print("No Categories Available.")
        return

    print("Grocery")

    for category, codes in categories["Grocery"].items():

        print("  |--", category)

        for code in codes:

            product = products.get(code)

            if product:
                print("      |--", product["name"])


# ==========================================
# 14. PERFORMANCE TEST
# ==========================================

def performance_test():

    print("\n--- PERFORMANCE TEST ---")

    search_count = 1000

    for size in [100, 1000, 10000]:

        test_products = {
            f"P{i:05d}": f"Product {i}"
            for i in range(size)
        }

        target = f"P{size - 1:05d}"

        test_list = list(test_products.items())

        # Dictionary Search

        start = time.perf_counter()

        for _ in range(search_count):
            test_products.get(target)

        dictionary_time = time.perf_counter() - start

        # Linear Search

        start = time.perf_counter()

        for _ in range(search_count):

            for code, name in test_list:

                if code == target:
                    break

        linear_time = time.perf_counter() - start

        print("\nRecords:", size)
        print("Target:", target)

        print(
            "Dictionary Average:",
            dictionary_time / search_count,
            "seconds"
        )

        print(
            "Linear Search Average:",
            linear_time / search_count,
            "seconds"
        )

        del test_products
        del test_list


# ==========================================
# 15. MAIN MENU
# ==========================================

def main():

    print("=" * 50)
    print("       GROCERY SHOP MANAGEMENT SYSTEM")
    print("=" * 50)

    print("Grocery Shop System Started Successfully!")

    while True:

        print("\n========== MAIN MENU ==========")

        print("1. Add Product")
        print("2. Display Products")
        print("3. Search Product")
        print("4. Add Order")
        print("5. Process Order")
        print("6. Pending Orders")
        print("7. View Search History")
        print("8. Previous Product")
        print("9. Display Linked List")
        print("10. Display Categories")
        print("11. Performance Test")
        print("12. Exit")

        choice = input("\nEnter Your Choice: ").strip()

        if choice == "1":
            add_product()

        elif choice == "2":
            display_products()

        elif choice == "3":
            search_product()

        elif choice == "4":
            add_order()

        elif choice == "5":
            process_order()

        elif choice == "6":
            view_orders()

        elif choice == "7":
            view_history()

        elif choice == "8":
            previous_product()

        elif choice == "9":
            display_linked_list()

        elif choice == "10":
            display_categories()

        elif choice == "11":
            performance_test()

        elif choice == "12":
            print("Thank You for Using Grocery Shop System!")
            break

        else:
            print("Invalid Choice. Please Try Again.")


# ==========================================
# 16. PROGRAM EXECUTION
# ==========================================

if __name__ == "__main__":
    main()
