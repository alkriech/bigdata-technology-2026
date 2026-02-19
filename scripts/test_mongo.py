from pymongo import MongoClient

uri = "mongodb+srv://alyamedina12_db_user:ayamgoreng@cluster0bigdata.owwef4o.mongodb.net/?appName=Cluster0bigdata"

try:
    client = MongoClient(uri)
    print("Koneksi berhasil!")
    print(client.list_database_names())
except Exception as e:
    print("Koneksi gagal:", e)