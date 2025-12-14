"""
Google Cloud Spanner Example

This script demonstrates basic CRUD operations with Spanner.
Spanner is ideal for applications requiring ACID transactions and strong consistency.
"""

from google.cloud import spanner
from google.cloud.spanner_v1 import param_types
import time


class SpannerExample:
    def __init__(self, project_id, instance_id, database_id):
        """
        Initialize Spanner client and database.
        
        Args:
            project_id: GCP project ID
            instance_id: Spanner instance ID
            database_id: Database name
        """
        self.project_id = project_id
        self.instance_id = instance_id
        self.database_id = database_id
        
        # Initialize client
        self.client = spanner.Client(project=project_id)
        self.instance = self.client.instance(instance_id)
        self.database = self.instance.database(database_id)
    
    def create_database_if_not_exists(self):
        """Create database if it doesn't exist."""
        if not self.database.exists():
            print(f"Creating database {self.database_id}...")
            self.database.create()
            print(f"Database {self.database_id} created successfully!")
        else:
            print(f"Database {self.database_id} already exists.")
    
    def create_table_schema(self):
        """Create table schema with DDL statements."""
        ddl_statements = [
            """CREATE TABLE Users (
                UserId STRING(36) NOT NULL,
                Name STRING(100) NOT NULL,
                Email STRING(255) NOT NULL,
                Age INT64,
                City STRING(100),
                CreatedAt TIMESTAMP NOT NULL OPTIONS (allow_commit_timestamp=true),
            ) PRIMARY KEY (UserId)""",
            
            """CREATE TABLE Orders (
                OrderId STRING(36) NOT NULL,
                UserId STRING(36) NOT NULL,
                ProductName STRING(255) NOT NULL,
                Amount FLOAT64 NOT NULL,
                Status STRING(20) NOT NULL,
                CreatedAt TIMESTAMP NOT NULL OPTIONS (allow_commit_timestamp=true),
            ) PRIMARY KEY (OrderId)""",
            
            """CREATE INDEX idx_orders_userid ON Orders(UserId)"""
        ]
        
        print("Creating/updating table schema...")
        operation = self.database.update_ddl(ddl_statements)
        print("Waiting for operation to complete...")
        operation.result()  # Wait for operation to complete
        print("Schema created/updated successfully!")
    
    def insert_data(self, table_name, columns, values):
        """
        Insert data into a table.
        
        Args:
            table_name: Name of the table
            columns: List of column names
            values: List of values (can be list of lists for multiple rows)
        """
        def _insert(transaction):
            transaction.insert(
                table=table_name,
                columns=columns,
                values=values
            )
        
        self.database.run_in_transaction(_insert)
        print(f"Data inserted into {table_name}")
    
    def query_data(self, query, params=None, param_types=None):
        """
        Execute a SQL query.
        
        Args:
            query: SQL query string
            params: Query parameters (dict)
            param_types: Parameter types (dict)
        """
        print(f"\nExecuting query: {query}")
        
        with self.database.snapshot() as snapshot:
            if params:
                results = snapshot.execute_sql(query, params=params, param_types=param_types)
            else:
                results = snapshot.execute_sql(query)
            
            rows = list(results)
            print(f"Found {len(rows)} row(s):")
            for row in rows:
                print(f"  {dict(row)}")
            
            return rows
    
    def update_data(self, table_name, columns, values, where_clause=None):
        """
        Update data in a table.
        
        Args:
            table_name: Name of the table
            columns: List of column names
            values: List of values
            where_clause: Optional WHERE clause conditions
        """
        def _update(transaction):
            transaction.update(
                table=table_name,
                columns=columns,
                values=values
            )
        
        self.database.run_in_transaction(_update)
        print(f"Data updated in {table_name}")
    
    def delete_data(self, table_name, key_set):
        """
        Delete data from a table.
        
        Args:
            table_name: Name of the table
            key_set: KeySet object specifying which rows to delete
        """
        def _delete(transaction):
            transaction.delete(
                table=table_name,
                keyset=key_set
            )
        
        self.database.run_in_transaction(_delete)
        print(f"Data deleted from {table_name}")
    
    def transaction_example(self):
        """
        Example of a multi-table transaction demonstrating ACID properties.
        This creates an order and updates user information atomically.
        """
        print("\n--- Transaction Example ---")
        
        def _transaction(transaction):
            # Read user data
            user_id = "user#001"
            user_result = transaction.read(
                table="Users",
                columns=["UserId", "Name", "Email"],
                keyset=spanner.KeySet(keys=[(user_id,)]),
                limit=1
            )
            user = list(user_result)[0]
            print(f"Read user: {dict(user)}")
            
            # Create order
            order_id = f"order#{int(time.time())}"
            transaction.insert(
                table="Orders",
                columns=["OrderId", "UserId", "ProductName", "Amount", "Status", "CreatedAt"],
                values=[(order_id, user_id, "Laptop", 999.99, "PENDING", spanner.COMMIT_TIMESTAMP)]
            )
            
            # Update user (example: could update last order date, etc.)
            # This demonstrates that both operations happen atomically
            
            print(f"Created order: {order_id}")
        
        self.database.run_in_transaction(_transaction)
        print("Transaction completed successfully!")


def main():
    """Example usage of Spanner operations."""
    # Configuration - Update these with your values
    PROJECT_ID = "your-project-id"
    INSTANCE_ID = "your-instance-id"
    DATABASE_ID = "example-db"
    
    print("=" * 60)
    print("Google Cloud Spanner Example")
    print("=" * 60)
    
    # Initialize
    sp = SpannerExample(PROJECT_ID, INSTANCE_ID, DATABASE_ID)
    
    # Create database
    sp.create_database_if_not_exists()
    
    # Create schema
    sp.create_table_schema()
    
    # Insert data
    print("\n--- Inserting Data ---")
    current_time = spanner.COMMIT_TIMESTAMP
    
    sp.insert_data(
        "Users",
        ["UserId", "Name", "Email", "Age", "City", "CreatedAt"],
        [
            ("user#001", "Alice", "alice@example.com", 28, "San Francisco", current_time),
            ("user#002", "Bob", "bob@example.com", 35, "New York", current_time),
            ("user#003", "Charlie", "charlie@example.com", 42, "Seattle", current_time),
        ]
    )
    
    sp.insert_data(
        "Orders",
        ["OrderId", "UserId", "ProductName", "Amount", "Status", "CreatedAt"],
        [
            ("order#001", "user#001", "Laptop", 999.99, "COMPLETED", current_time),
            ("order#002", "user#001", "Mouse", 29.99, "PENDING", current_time),
            ("order#003", "user#002", "Keyboard", 79.99, "COMPLETED", current_time),
        ]
    )
    
    # Query data
    print("\n--- Querying Data ---")
    sp.query_data("SELECT * FROM Users WHERE Age > 30")
    
    sp.query_data(
        "SELECT u.Name, u.Email, o.ProductName, o.Amount FROM Users u JOIN Orders o ON u.UserId = o.UserId WHERE o.Status = 'COMPLETED'"
    )
    
    # Parameterized query
    print("\n--- Parameterized Query ---")
    sp.query_data(
        "SELECT * FROM Users WHERE UserId = @user_id",
        params={"user_id": "user#001"},
        param_types={"user_id": param_types.STRING}
    )
    
    # Update data
    print("\n--- Updating Data ---")
    sp.update_data(
        "Users",
        ["UserId", "Age"],
        [("user#001", 29)]  # Update Alice's age
    )
    
    # Verify update
    sp.query_data("SELECT * FROM Users WHERE UserId = 'user#001'")
    
    # Transaction example
    sp.transaction_example()
    
    # Delete data
    print("\n--- Deleting Data ---")
    from google.cloud.spanner_v1 import KeySet
    key_set = KeySet(keys=[("user#003",)])
    sp.delete_data("Users", key_set)
    
    # Verify deletion
    sp.query_data("SELECT COUNT(*) as total FROM Users")
    
    print("\n" + "=" * 60)
    print("Spanner example completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()

