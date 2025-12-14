"""
Bigtable vs Spanner Comparison Demo

This script demonstrates the key differences between Bigtable and Spanner
through side-by-side examples.
"""

import time
from bigtable_example import BigtableExample
from spanner_example import SpannerExample


def print_section(title):
    """Print a formatted section header."""
    print("\n" + "=" * 80)
    print(f"  {title}")
    print("=" * 80)


def compare_data_models():
    """Compare the data models of Bigtable and Spanner."""
    print_section("Data Model Comparison")
    
    print("\n📊 BIGTABLE (NoSQL Wide-Column Store):")
    print("   - Schema-less design")
    print("   - Row key + Column families + Columns + Values")
    print("   - Example structure:")
    print("     Row Key: 'user#001'")
    print("     Column Family 'cf1': {name: 'Alice', email: 'alice@example.com'}")
    print("     Column Family 'cf2': {age: '28', city: 'San Francisco'}")
    
    print("\n📊 SPANNER (Relational Database):")
    print("   - Schema-based with tables, columns, and relationships")
    print("   - SQL interface with JOINs, transactions, etc.")
    print("   - Example structure:")
    print("     Table: Users")
    print("     Columns: UserId, Name, Email, Age, City")
    print("     Relationships: Foreign keys, JOINs between tables")


def compare_operations():
    """Compare common operations between Bigtable and Spanner."""
    print_section("Operation Comparison")
    
    operations = [
        {
            "operation": "Write Data",
            "bigtable": "Row-based writes with column families\n     bt.write_data('user#001', {'cf1': {'name': 'Alice'}})",
            "spanner": "SQL INSERT or transaction.insert()\n     sp.insert_data('Users', ['UserId', 'Name'], [('user#001', 'Alice')])"
        },
        {
            "operation": "Read Data",
            "bigtable": "Read by row key or scan with filters\n     bt.read_data('user#001')\n     bt.read_rows_with_filter(prefix='user#')",
            "spanner": "SQL SELECT queries with JOINs\n     sp.query_data('SELECT * FROM Users WHERE Age > 30')"
        },
        {
            "operation": "Update Data",
            "bigtable": "Overwrite cells (versioned)\n     bt.write_data('user#001', {'cf1': {'age': '29'}})",
            "spanner": "SQL UPDATE or transaction.update()\n     sp.update_data('Users', ['UserId', 'Age'], [('user#001', 29)])"
        },
        {
            "operation": "Transactions",
            "bigtable": "Limited - single row operations\n     No multi-row transactions",
            "spanner": "Full ACID transactions across tables\n     sp.database.run_in_transaction(callback)"
        },
        {
            "operation": "Query Language",
            "bigtable": "Custom API with filters\n     RowKeyRegexFilter, ColumnRangeFilter, etc.",
            "spanner": "Standard SQL\n     SELECT, JOIN, WHERE, GROUP BY, etc."
        }
    ]
    
    for op in operations:
        print(f"\n🔹 {op['operation']}:")
        print(f"   Bigtable: {op['bigtable']}")
        print(f"   Spanner:  {op['spanner']}")


def compare_use_cases():
    """Compare typical use cases for each database."""
    print_section("Use Case Comparison")
    
    print("\n✅ BIGTABLE is ideal for:")
    print("   • Time-series data (IoT sensors, metrics)")
    print("   • High-throughput analytics (ad tech, clickstream)")
    print("   • Real-time data ingestion")
    print("   • Large-scale data with simple access patterns")
    print("   • When you need very low latency and high throughput")
    print("   • When eventual consistency is acceptable")
    
    print("\n✅ SPANNER is ideal for:")
    print("   • Financial transactions (banking, payments)")
    print("   • Inventory management systems")
    print("   • Multi-region applications requiring consistency")
    print("   • Applications with complex relationships")
    print("   • When you need ACID transactions")
    print("   • When you need strong consistency globally")


def compare_performance():
    """Compare performance characteristics."""
    print_section("Performance Characteristics")
    
    print("\n⚡ BIGTABLE:")
    print("   • Latency: Very low (milliseconds)")
    print("   • Throughput: Very high (millions of ops/sec)")
    print("   • Scalability: Horizontal, automatic")
    print("   • Consistency: Eventual (single region)")
    print("   • Cost: Lower for high-volume workloads")
    
    print("\n⚡ SPANNER:")
    print("   • Latency: Low (milliseconds to low seconds)")
    print("   • Throughput: High (thousands to millions of ops/sec)")
    print("   • Scalability: Automatic sharding and replication")
    print("   • Consistency: Strong (global)")
    print("   • Cost: Higher but includes more features")


def demonstrate_code_examples():
    """Show code examples for both databases."""
    print_section("Code Examples")
    
    print("\n📝 BIGTABLE Example:")
    print("""
    # Initialize
    bt = BigtableExample(project_id, instance_id, table_id)
    bt.create_table_if_not_exists()
    
    # Write
    bt.write_data("user#001", {
        'cf1': {'name': 'Alice', 'email': 'alice@example.com'},
        'cf2': {'age': '28', 'city': 'San Francisco'}
    })
    
    # Read
    bt.read_data("user#001")
    bt.read_rows_with_filter(row_key_prefix="user#", limit=10)
    """)
    
    print("\n📝 SPANNER Example:")
    print("""
    # Initialize
    sp = SpannerExample(project_id, instance_id, database_id)
    sp.create_database_if_not_exists()
    sp.create_table_schema()
    
    # Write
    sp.insert_data("Users", 
                   ["UserId", "Name", "Email", "Age"],
                   [("user#001", "Alice", "alice@example.com", 28)])
    
    # Read with SQL
    sp.query_data("SELECT * FROM Users WHERE Age > 30")
    sp.query_data("""
        SELECT u.Name, o.ProductName 
        FROM Users u 
        JOIN Orders o ON u.UserId = o.UserId
    """)
    
    # Transaction
    def transaction(transaction):
        transaction.insert("Orders", ...)
        transaction.update("Users", ...)
    sp.database.run_in_transaction(transaction)
    """)


def decision_guide():
    """Provide a decision guide for choosing between Bigtable and Spanner."""
    print_section("Decision Guide: When to Use Which?")
    
    print("\n🤔 Choose BIGTABLE if:")
    print("   ✓ You need very high throughput (millions of ops/sec)")
    print("   ✓ Your data is time-series or event-based")
    print("   ✓ You have simple access patterns (by key or range)")
    print("   ✓ Eventual consistency is acceptable")
    print("   ✓ Cost optimization is important")
    print("   ✓ You're doing analytics or real-time processing")
    
    print("\n🤔 Choose SPANNER if:")
    print("   ✓ You need ACID transactions across multiple rows/tables")
    print("   ✓ You need strong consistency globally")
    print("   ✓ You have complex relationships between data")
    print("   ✓ You need SQL queries with JOINs")
    print("   ✓ You're building a transactional application")
    print("   ✓ Multi-region consistency is critical")
    
    print("\n💡 Hybrid Approach:")
    print("   Many applications use both:")
    print("   • Spanner for transactional data (users, orders, inventory)")
    print("   • Bigtable for analytics, logs, time-series data")


def main():
    """Run the complete comparison demo."""
    print("\n" + "=" * 80)
    print(" " * 20 + "BIGTABLE vs SPANNER COMPARISON")
    print("=" * 80)
    
    compare_data_models()
    compare_operations()
    compare_use_cases()
    compare_performance()
    demonstrate_code_examples()
    decision_guide()
    
    print("\n" + "=" * 80)
    print(" " * 25 + "COMPARISON COMPLETE")
    print("=" * 80)
    print("\n💡 Next Steps:")
    print("   1. Update configuration in bigtable_example.py and spanner_example.py")
    print("   2. Set up your GCP instances in the Cloud Console")
    print("   3. Run: python bigtable_example.py")
    print("   4. Run: python spanner_example.py")
    print("   5. Experiment with both to see which fits your use case!")
    print()


if __name__ == "__main__":
    main()

