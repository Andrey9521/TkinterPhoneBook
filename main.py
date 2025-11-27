from pymongo import MongoClient, errors
from GuiPhoneBook import run_gui


url = "mongodb+srv://abaranetz2011_db_user:MT4SDWUxYVdTXNC3@testdb.jafr1dw.mongodb.net/?appName=HomeWork"
client = MongoClient(url)

try:
    client.server_info()
    client.admin.command('ping')
    print("Connected to MongoDB")
except errors.ServerSelectionTimeoutError:
    print("Server not found")

db = client['MyDb']
collection = db['PhoneBook']

run_gui(collection)







