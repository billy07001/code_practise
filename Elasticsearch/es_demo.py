from elasticsearch import Elasticsearch

# 初始化 Elasticsearch client
es = Elasticsearch("http://localhost:9200")

# 檢查是否成功連線
if es.ping():
    print("✅ 成功連線到 Elasticsearch")
else:
    print("❌ 連線失敗")
    exit()

# 設定 index 名稱
index_name = "test-index"

# 建立 index（若已存在則忽略）
es.options(ignore_status=[400]).indices.create(index=index_name)

# 要寫入的文件
doc = {
    "title": "Elasticsearch Demo",
    "content": "這是一筆測試資料",
    "timestamp": "2025-08-07T21:00:00"
}

# 插入文件（正確指定 headers）
response = es.options(
    headers={
        "Accept": "application/vnd.elasticsearch+json; compatible-with=8",
        "Content-Type": "application/vnd.elasticsearch+json; compatible-with=8"
    }
).index(index=index_name, document=doc)

print("✅ 成功寫入文件：", response)
