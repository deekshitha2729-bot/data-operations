import pandas as pd
from elasticsearch import Elasticsearch, helpers

# --- CONNECT TO ELASTICSEARCH ---
client = Elasticsearch(
    "https://miniproject-a4b243.es.us-central1.gcp.elastic.cloud:443",
    api_key="SFVTV1NKb0JwRHd1UnpBMWI1a2Q6Q2VGTlFOandmWVF1Q2RlTDFjajNTdw==",
    verify_certs=False  # Set to True in production
)

index_name = "it_assets_inventory"

# --- LOAD CSV ---
try:
    df = pd.read_csv("it_asset_inventory_cleaned.csv")
    print(f"📘 Loaded {len(df)} rows from CSV.")
except Exception as e:
    print("❌ Error loading CSV:", e)
    exit()

# --- CONVERT TO LIST OF DICTS ---
records = df.to_dict(orient="records")

# --- BULK INDEX INTO ELASTICSEARCH ---
try:
    actions = [{"_index": index_name, "_source": record} for record in records]
    helpers.bulk(client, actions)
    print("✅ Data indexed successfully!")
except Exception as e:
    print("❌ Error during indexing:", e)
    exit()

# --- VERIFY DATA ---
try:
    res = client.search(index=index_name, query={"match_all": {}}, size=5)
    print("🔍 Sample indexed documents:")
    for hit in res["hits"]["hits"]:
        print(hit["_source"])
except Exception as e:
    print("❌ Error during search:", e)