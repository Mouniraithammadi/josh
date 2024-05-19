# import json
# import pymongo
# from tqdm import tqdm 
# mongo_url = "mongodb+srv://aithamadimounir3:ggfJCM3mbwVFwi2j@josh.i1n0gi3.mongodb.net/?retryWrites=true&w=majority&appName=josh"
# # Connect to MongoDB
# client =  client = pymongo.MongoClient(mongo_url)
# db = client['lake']
# collection = db['property']

# # # Read data from JSONL file
# # with open('data.jsonl', 'r') as f:
# #     lines = f.readlines()

# # # Insert documents into MongoDB
# # for line in tqdm(lines):
# #     doc = json.loads(line)
# #     collection.insert_one(doc)
# collection.insert_one({"name" :"mounir"})
# print("Data inserted successfully!")

from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
uri = "mongodb+srv://aithamadimounir3:<password>@josh.i1n0gi3.mongodb.net/?retryWrites=true&w=majority&appName=josh"
# Create a new client and connect to the server
client = MongoClient(uri, server_api=ServerApi('1'))
# Send a ping to confirm a successful connection
try:
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print(e)