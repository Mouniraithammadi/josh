import json
import pymongo
from tqdm import tqdm 

# MongoDB connection string
mongo_url = "mongodb+srv://aithamadimounir3:ggfJCM3mbwVFwi2j@josh.i1n0gi3.mongodb.net/?retryWrites=true&w=majority&appName=josh"
# Connect to MongoDB
client = pymongo.MongoClient(mongo_url)
db = client['lake']
collection = db['property']

def insert(row):
    try:
        # Insert a document into the collection
        collection.insert_one(row)
        return True
    except:
        # Return False if insertion fails
        return False

def update(row):
    try:
        # Update a document if it exists, insert if it doesn't
        collection.update_one(
            {"altKey": row["altKey"]},
            {"$setOnInsert": row},
            upsert=True
        )
        return True 
    except:
        # Return False if update fails
        return False

def update_by_date(row):
    # Get the transfer date from the new row
    transferDate = row["transferDate"]
    # Find the existing document with the same ALTKEY
    old_row = collection.find_one({"ALTKEY": row["ALTKEY"]})
    old_transferDate = old_row.get("transferDate")
    
    # Convert transfer dates to integers for comparison
    if transferDate:
        transferDate = int(transferDate)
    if old_transferDate:
        old_transferDate = int(old_transferDate)
    
    # Update the document if the new transfer date is more recent or equal
    if transferDate and old_transferDateand  and transferDate >= old_transferDate:
        update(row=row)





# Function to insert or update in batches
def insert_batch(records):
    operations = []
    for record in records:
        alt_key = record['altKey']
        new_transfer_date = record['transferDateObject']
        
        update_fields = {k: v for k, v in record.items() if k != 'transferDateObject'}
        
        operations.append(pymongo.UpdateOne(
            {'altKey': alt_key, '$or': [{'transferDateObject': {'$lt': new_transfer_date}}, {'transferDateObject': {'$exists': False}}]},
            {'$set': update_fields, '$setOnInsert': {'transferDateObject': new_transfer_date}},
            upsert=True
        ))
    if operations:
        collection.bulk_write(operations, ordered=False)
if __name__ == "__main__":
    # Read data from JSONL file
    with open('../docs/data.jsonl', 'r') as f:
        lines = f.readlines()

    # Insert documents into MongoDB with progress bar
    for line in tqdm(lines):
        doc = json.loads(line)
        collection.insert_one(doc)
