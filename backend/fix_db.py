# fix_db.py
from database.mongo import db

def run_migration():
    print("Connecting to database...")
    tenants_collection = db["tenants"]
    
    # We use $set to add the field to any document where it doesn't exist
    query = {"tokens_since_last_pay": {"$exists": False}}
    update = {"$set": {"tokens_since_last_pay": 0}}
    
    result = tenants_collection.update_many(query, update)
    
    print(f"✅ Migration successful!")
    print(f"Documents checked: {result.matched_count}")
    print(f"Documents updated: {result.modified_count}")

if __name__ == "__main__":
    run_migration()