"""
Google Cloud Bigtable Example

This script demonstrates basic CRUD operations with Bigtable.
Bigtable is ideal for high-throughput, low-latency workloads.
"""

from google.cloud import bigtable
from google.cloud.bigtable import column_family
from google.cloud.bigtable.row_filters import RowFilter, RowKeyRegexFilter
import time


class BigtableExample:
    def __init__(self, project_id, instance_id, table_id):
        """
        Initialize Bigtable client and table.
        
        Args:
            project_id: GCP project ID
            instance_id: Bigtable instance ID
            table_id: Table name
        """
        self.project_id = project_id
        self.instance_id = instance_id
        self.table_id = table_id
        
        # Initialize client
        self.client = bigtable.Client(project=project_id, admin=True)
        self.instance = self.client.instance(instance_id)
        self.table = self.instance.table(table_id)
    
    def create_table_if_not_exists(self):
        """Create table with column families if it doesn't exist."""
        if not self.table.exists():
            print(f"Creating table {self.table_id}...")
            # Define column families
            max_versions_rule = column_family.MaxVersionsRule(3)
            column_families = {
                'cf1': max_versions_rule,  # Column family 1
                'cf2': max_versions_rule,  # Column family 2
            }
            self.table.create(column_families=column_families)
            print(f"Table {self.table_id} created successfully!")
        else:
            print(f"Table {self.table_id} already exists.")
    
    def write_data(self, row_key, data_dict):
        """
        Write data to Bigtable.
        
        Args:
            row_key: Unique row identifier
            data_dict: Dictionary with column family:column:value structure
                      Example: {'cf1': {'name': 'John', 'age': '30'}}
        """
        row = self.table.row(row_key)
        
        for column_family_name, columns in data_dict.items():
            for column_name, value in columns.items():
                row.set_cell(
                    column_family_name,
                    column_name.encode('utf-8'),
                    value.encode('utf-8'),
                    timestamp=time.time() * 1000000  # Microseconds
                )
        
        row.commit()
        print(f"Data written for row key: {row_key}")
    
    def read_data(self, row_key):
        """
        Read data from a specific row.
        
        Args:
            row_key: Row key to read
        """
        row = self.table.read_row(row_key)
        
        if row:
            print(f"\nData for row key '{row_key}':")
            for column_family_id, columns in row.cells.items():
                print(f"  Column Family: {column_family_id}")
                for column, cells in columns.items():
                    for cell in cells:
                        print(f"    {column.decode('utf-8')}: {cell.value.decode('utf-8')}")
        else:
            print(f"No data found for row key: {row_key}")
        
        return row
    
    def read_rows_with_filter(self, row_key_prefix=None, limit=10):
        """
        Read multiple rows, optionally filtered by prefix.
        
        Args:
            row_key_prefix: Optional prefix to filter rows
            limit: Maximum number of rows to return
        """
        print(f"\nReading rows (limit: {limit})...")
        
        if row_key_prefix:
            filter_obj = RowKeyRegexFilter(row_key_prefix.encode('utf-8'))
            rows = self.table.read_rows(filter_=filter_obj, limit=limit)
        else:
            rows = self.table.read_rows(limit=limit)
        
        for row in rows:
            print(f"\nRow key: {row.row_key.decode('utf-8')}")
            for column_family_id, columns in row.cells.items():
                for column, cells in columns.items():
                    for cell in cells:
                        print(f"  {column_family_id}:{column.decode('utf-8')} = {cell.value.decode('utf-8')}")
    
    def delete_row(self, row_key):
        """
        Delete a row.
        
        Args:
            row_key: Row key to delete
        """
        row = self.table.row(row_key)
        row.delete()
        row.commit()
        print(f"Row '{row_key}' deleted successfully")
    
    def delete_column_family(self, column_family_name):
        """
        Delete a column family (admin operation).
        
        Args:
            column_family_name: Name of column family to delete
        """
        try:
            self.table.delete_column_family(column_family_name)
            print(f"Column family '{column_family_name}' deleted successfully")
        except Exception as e:
            print(f"Error deleting column family: {e}")


def main():
    """Example usage of Bigtable operations."""
    # Configuration - Update these with your values
    PROJECT_ID = "your-project-id"
    INSTANCE_ID = "your-instance-id"
    TABLE_ID = "example-table"
    
    print("=" * 60)
    print("Google Cloud Bigtable Example")
    print("=" * 60)
    
    # Initialize
    bt = BigtableExample(PROJECT_ID, INSTANCE_ID, TABLE_ID)
    
    # Create table
    bt.create_table_if_not_exists()
    
    # Write data
    print("\n--- Writing Data ---")
    bt.write_data(
        "user#001",
        {
            'cf1': {
                'name': 'Alice',
                'email': 'alice@example.com'
            },
            'cf2': {
                'age': '28',
                'city': 'San Francisco'
            }
        }
    )
    
    bt.write_data(
        "user#002",
        {
            'cf1': {
                'name': 'Bob',
                'email': 'bob@example.com'
            },
            'cf2': {
                'age': '35',
                'city': 'New York'
            }
        }
    )
    
    # Read single row
    print("\n--- Reading Single Row ---")
    bt.read_data("user#001")
    
    # Read multiple rows
    print("\n--- Reading Multiple Rows ---")
    bt.read_rows_with_filter(row_key_prefix="user#", limit=5)
    
    # Read all rows
    print("\n--- Reading All Rows ---")
    bt.read_rows_with_filter(limit=10)
    
    print("\n" + "=" * 60)
    print("Bigtable example completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()

