"""
Configuration Example

Copy this file to config.py and update with your GCP project details.
DO NOT commit config.py to version control.
"""

# Google Cloud Project Configuration
PROJECT_ID = "your-project-id"

# Bigtable Configuration
BIGTABLE_INSTANCE_ID = "your-bigtable-instance-id"
BIGTABLE_TABLE_ID = "example-table"

# Spanner Configuration
SPANNER_INSTANCE_ID = "your-spanner-instance-id"
SPANNER_DATABASE_ID = "example-db"

# Optional: Service Account Key Path
# If not set, will use Application Default Credentials
SERVICE_ACCOUNT_KEY_PATH = None  # or "path/to/credentials.json"

