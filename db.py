import json
import pymongo
from tqdm import tqdm 
mongo_url = "mongodb+srv://aithamadimounir3:ggfJCM3mbwVFwi2j@josh.i1n0gi3.mongodb.net/?retryWrites=true&w=majority&appName=josh"
# Connect to MongoDB
client =  client = pymongo.MongoClient(mongo_url)
db = client['lake']
collection = db['property']

def insert(row ):
    try:
        collection.insert_one(doc)
        return True
    except:
        return False

def update(row):
    try:
        collection.update_one(
                {"ALTKEY": row["ALTKEY"]},
                {"$setOnInsert": row},
                upsert=True
            )
        return True 
    except:
        return False
def update_by_date(row):
    transferDate = row["transferDate"]
    old_row  = collection.find_one({"ALTKEY": row["ALTKEY"]})
    old_transferDate = old_row.get("transferDate")
    if transferDate:
        transferDate = int(transferDate)
    if old_transferDate:
        old_transferDate = int(old_transferDate)
    if transferDate >= old_transferDate:
        update(row=row)
    
if __name__=="__main__":
    # Read data from JSONL file
    with open('data.jsonl', 'r') as f:
        lines = f.readlines()

    # Insert documents into MongoDB
    for line in tqdm(lines):
        doc = json.loads(line)
        collection.insert_one(doc)


