
from pymongo import MongoClient

try:
    MONGO_URI = "mongodb+srv://rekhh086_db_user:S1lSu6qyDX2YdzoA@cluster0.rvpbjfk.mongodb.net/?appName=Cluster0"
    client =  MongoClient(MONGO_URI)

    client.admin.command("ping")

    db = client["SSUS"]

    students_collection = db["students"]
    marks_collection = db["marks"]
    attandance_collection = db["attandance"]
    bmi_collection = db["bmi_reports"]

    print("MongoDB Connected Successfully")

except Exception as e:
    print("MongoDB Error" , e)