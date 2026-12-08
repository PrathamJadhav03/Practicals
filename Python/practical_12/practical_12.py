"""
Practical 12: Inventory Management System using MongoDB
Create an inventory management application using Python and MongoDB.
Maintain product details such as product ID, name, category, quantity and price.
Implement stock insertion, modification, deletion and searching.
Include transaction-like operations for stock updates and demonstrate
appropriate cursor operations and error handling.
"""

import re
from pymongo import MongoClient, ASCENDING
from pymongo.errors import ConnectionFailure, DuplicateKeyError, OperationFailure, PyMongoError


# --------------------------------------------------
# MongoDB Connection
# --------------------------------------------------

def connect_to_db():
    try:
        client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=5000)
        client.admin.command("ping")
        print("Connected to MongoDB successfully.")
        db = client["InventoryDB"]
        return client, db
    except ConnectionFailure:
        print("Error: Could not connect to MongoDB server.")
        print("Make sure MongoDB is running on localhost:27017")
        return None, None


# --------------------------------------------------
# Insert Sample Data
# --------------------------------------------------

def insert_sample_data(collection):
    """Insert sample product records if the collection is empty."""
    collection.create_index("product_id", unique=True)

    if collection.count_documents({}) > 0:
        print("Sample data already exists.")
        return

    products = [
        {"product_id": "P001", "name": "Laptop", "category": "Electronics", "quantity": 50, "price": 55000.00},
        {"product_id": "P002", "name": "Wireless Mouse", "category": "Electronics", "quantity": 200, "price": 500.00},
        {"product_id": "P003", "name": "Office Chair", "category": "Furniture", "quantity": 30, "price": 8000.00},
        {"product_id": "P004", "name": "Notebook", "category": "Stationery", "quantity": 500, "price": 50.00},
        {"product_id": "P005", "name": "Monitor", "category": "Electronics", "quantity": 40, "price": 15000.00},
        {"product_id": "P006", "name": "Desk", "category": "Furniture", "quantity": 20, "price": 12000.00},
    ]

    result = collection.insert_many(products)
    print(f"Inserted {len(result.inserted_ids)} sample products.")


# --------------------------------------------------
# CRUD Operations
# --------------------------------------------------

def add_product(collection):
    """Add a new product to inventory."""
    product_id = input("Enter Product ID: ").strip()
    if not product_id:
        print("Product ID cannot be empty.")
        return

    if collection.find_one({"product_id": product_id}):
        print(f"Product with ID {product_id} already exists.")
        return

    name = input("Enter Product Name: ").strip()
    category = input("Enter Category: ").strip()
    quantity = int(input("Enter Quantity: "))
    price = float(input("Enter Price: "))

    if quantity < 0 or price < 0:
        raise ValueError("Quantity and price cannot be negative.")

    product = {
        "product_id": product_id,
        "name": name,
        "category": category,
        "quantity": quantity,
        "price": price
    }

    collection.insert_one(product)
    print("Product added successfully.")


def display_all_products(collection):
    """Display products using cursor operations (sort, batch_size, skip, limit)."""
    total_count = collection.count_documents({})
    if total_count == 0:
        print("No products found in inventory.")
        return

    page_size = 5
    skip = 0

    while skip < total_count:
        # Cursor operations: sort, skip, limit, batch_size
        cursor = (
            collection.find()
            .sort("product_id", ASCENDING)
            .skip(skip)
            .limit(page_size)
            .batch_size(page_size)
        )

        print(f"\nShowing products {skip + 1} to {min(skip + page_size, total_count)} of {total_count}:")
        print("{:<10} {:<20} {:<15} {:<10} {:<10}".format(
            "ID", "Name", "Category", "Qty", "Price"
        ))
        print("-" * 65)

        for product in cursor:
            print("{:<10} {:<20} {:<15} {:<10} ₹{:<10.2f}".format(
                product["product_id"],
                product["name"],
                product["category"],
                product["quantity"],
                product["price"]
            ))

        skip += page_size
        if skip < total_count:
            next_page = input("\nShow next page? (y/n): ").strip().lower()
            if next_page != "y":
                break


def search_product(collection):
    """Search products by ID, name, or category."""
    print("\nSearch by:")
    print("1. Product ID")
    print("2. Product Name")
    print("3. Category")

    choice = input("Enter choice: ").strip()

    if choice == "1":
        product_id = input("Enter Product ID: ").strip()
        query = {"product_id": product_id}
    elif choice == "2":
        name = input("Enter Product Name: ").strip()
        query = {"name": {"$regex": re.escape(name), "$options": "i"}}
    elif choice == "3":
        category = input("Enter Category: ").strip()
        query = {"category": {"$regex": re.escape(category), "$options": "i"}}
    else:
        print("Invalid choice.")
        return

    products = collection.find(query)
    count = 0

    for product in products:
        count += 1
        print(f"\n--- Product {count} ---")
        print(f"Product ID : {product['product_id']}")
        print(f"Name       : {product['name']}")
        print(f"Category   : {product['category']}")
        print(f"Quantity   : {product['quantity']}")
        print(f"Price      : ₹{product['price']:.2f}")

    if count == 0:
        print("No products found matching the criteria.")


def modify_product(collection):
    """Modify a product's details."""
    product_id = input("Enter Product ID to modify: ").strip()
    product = collection.find_one({"product_id": product_id})

    if not product:
        print("Product not found.")
        return

    print(f"\nModifying: {product['name']}")
    print("Leave blank to keep the current value.\n")

    name = input(f"Name [{product['name']}]: ").strip() or product["name"]
    category = input(f"Category [{product['category']}]: ").strip() or product["category"]

    qty_input = input(f"Quantity [{product['quantity']}]: ").strip()
    quantity = int(qty_input) if qty_input else product["quantity"]

    price_input = input(f"Price [{product['price']}]: ").strip()
    price = float(price_input) if price_input else product["price"]

    if quantity < 0 or price < 0:
        raise ValueError("Quantity and price cannot be negative.")

    result = collection.update_one(
        {"product_id": product_id},
        {"$set": {
            "name": name,
            "category": category,
            "quantity": quantity,
            "price": price
        }}
    )

    if result.modified_count > 0:
        print("Product updated successfully.")
    else:
        print("No changes were made.")


def delete_product(collection):
    """Delete a product from inventory."""
    product_id = input("Enter Product ID to delete: ").strip()
    product = collection.find_one({"product_id": product_id})

    if not product:
        print("Product not found.")
        return

    confirm = input(
        f"Are you sure you want to delete '{product['name']}'? (y/n): "
    ).strip()

    if confirm.lower() == "y":
        result = collection.delete_one({"product_id": product_id})
        if result.deleted_count > 0:
            print("Product deleted successfully.")
        else:
            print("Error: Could not delete the product.")
    else:
        print("Deletion cancelled.")


def _compensating_stock_transfer(collection, source_id, target_id, transfer_qty):
    """
    Transaction-like atomic/compensating stock transfer for standalone MongoDB.
    Uses a conditional $gte guard on source deduction and rolls back on failure.
    """
    source_update = collection.update_one(
        {"product_id": source_id, "quantity": {"$gte": transfer_qty}},
        {"$inc": {"quantity": -transfer_qty}}
    )

    if source_update.modified_count == 0:
        raise ValueError("Insufficient stock in source product.")

    try:
        target_update = collection.update_one(
            {"product_id": target_id},
            {"$inc": {"quantity": transfer_qty}}
        )
        if target_update.matched_count == 0:
            raise PyMongoError(f"Target product '{target_id}' disappeared during transfer.")
    except PyMongoError:
        collection.update_one(
            {"product_id": source_id},
            {"$inc": {"quantity": transfer_qty}}
        )
        raise


def stock_update_transaction(client, collection):
    """
    Stock transfer using MongoDB ACID transaction when supported (replica set),
    with automatic fallback to compensating rollback on standalone instances.
    """
    print("\n--- Stock Transfer (Transaction Operation) ---")

    source_id = input("Enter source Product ID: ").strip()
    target_id = input("Enter target Product ID: ").strip()
    transfer_qty = int(input("Enter quantity to transfer: "))

    if transfer_qty <= 0:
        raise ValueError("Transfer quantity must be a positive integer.")

    if source_id == target_id:
        print("Error: Source and target Product IDs must be different.")
        return

    source = collection.find_one({"product_id": source_id})
    target = collection.find_one({"product_id": target_id})

    if not source:
        print(f"Source product {source_id} not found.")
        return
    if not target:
        print(f"Target product {target_id} not found.")
        return
    if source["quantity"] < transfer_qty:
        print("Error: Insufficient stock in source product.")
        return

    try:
        with client.start_session() as session:
            with session.start_transaction():
                res = collection.update_one(
                    {"product_id": source_id, "quantity": {"$gte": transfer_qty}},
                    {"$inc": {"quantity": -transfer_qty}},
                    session=session
                )
                if res.modified_count == 0:
                    raise ValueError("Insufficient stock in source product.")

                collection.update_one(
                    {"product_id": target_id},
                    {"$inc": {"quantity": transfer_qty}},
                    session=session
                )
        print("Executed using MongoDB ACID session transaction.")
    except OperationFailure as exc:
        # Standalone MongoDB servers (non-replica-set) raise OperationFailure (code 20)
        if exc.code == 20 or "Transaction numbers are only allowed on a replica set" in str(exc):
            print("Standalone MongoDB detected; using compensating rollback transaction.")
            _compensating_stock_transfer(collection, source_id, target_id, transfer_qty)
        else:
            print(f"Transaction failed and rolled back. Error: {exc}")
            return
    except (PyMongoError, ValueError) as exc:
        print(f"Transaction failed and rolled back. Error: {exc}")
        return

    updated_source = collection.find_one({"product_id": source_id})
    updated_target = collection.find_one({"product_id": target_id})
    print(f"Successfully transferred {transfer_qty} units from {source['name']} to {target['name']}.")
    print(f"  {source['name']}: {updated_source['quantity']} units")
    print(f"  {target['name']}: {updated_target['quantity']} units")


def low_stock_report(collection):
    """Display products with quantity below a threshold using sorted cursor."""
    threshold = int(input("Enter low stock threshold: "))
    if threshold < 0:
        raise ValueError("Threshold cannot be negative.")

    products = collection.find(
        {"quantity": {"$lt": threshold}}
    ).sort("quantity", ASCENDING)

    count = 0
    print(f"\n--- Products with stock below {threshold} ---")
    for product in products:
        count += 1
        print(f"  {product['product_id']} | {product['name']} | Qty: {product['quantity']}")

    if count == 0:
        print("All products have sufficient stock.")
    else:
        print(f"Total low-stock products: {count}")


# --------------------------------------------------
# Main Menu
# --------------------------------------------------

def main():
    client, db = connect_to_db()
    if db is None:
        return

    collection = db["products"]

    try:
        insert_sample_data(collection)

        while True:
            print("\n========== INVENTORY MANAGEMENT SYSTEM ==========")
            print("1. Add Product")
            print("2. Display All Products")
            print("3. Search Product")
            print("4. Modify Product")
            print("5. Delete Product")
            print("6. Stock Transfer (Transaction)")
            print("7. Low Stock Report")
            print("8. Exit")

            choice = input("Enter your choice: ").strip()

            try:
                if choice == "1":
                    add_product(collection)
                elif choice == "2":
                    display_all_products(collection)
                elif choice == "3":
                    search_product(collection)
                elif choice == "4":
                    modify_product(collection)
                elif choice == "5":
                    delete_product(collection)
                elif choice == "6":
                    stock_update_transaction(client, collection)
                elif choice == "7":
                    low_stock_report(collection)
                elif choice == "8":
                    print("Exiting program. Goodbye!")
                    break
                else:
                    print("Invalid choice. Please try again.")

            except DuplicateKeyError:
                print("Database error: A product with this ID already exists.")
            except OperationFailure as e:
                print(f"Database operation failed: {e}")
            except PyMongoError as e:
                print(f"Database error: {e}")
            except ValueError as e:
                print(f"Input error: {e}")
            except Exception as e:
                print(f"Unexpected error: {e}")
    except PyMongoError as e:
        print(f"Database setup error: {e}")
    finally:
        if client is not None:
            client.close()


if __name__ == "__main__":
    main()
