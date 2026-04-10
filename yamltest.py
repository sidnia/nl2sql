import requests
from elasticsearch import Elasticsearch
from qdrant_client import QdrantClient
import pymysql

# 服务器配置（直接用你的地址，无需修改）
SERVER_IP = "101.37.80.167"
MYSQL_PWD = "Sql123123"

def test_elasticsearch():
    """测试 Elasticsearch 是否可访问"""
    try:
        es = Elasticsearch([f"http://{SERVER_IP}:9200"])
        if es.ping():
            return "✅ Elasticsearch 连接成功"
        else:
            return "❌ Elasticsearch 连接失败"
    except Exception as e:
        return f"❌ Elasticsearch 错误：{str(e)}"

def test_kibana():
    """测试 Kibana 是否可访问"""
    try:
        resp = requests.get(f"http://{SERVER_IP}:5601", timeout=5)
        if resp.status_code == 200:
            return "✅ Kibana 访问成功"
        else:
            return "❌ Kibana 访问失败"
    except Exception as e:
        return f"❌ Kibana 错误：{str(e)}"

def test_qdrant():
    """测试 Qdrant 向量数据库是否可访问"""
    try:
        client = QdrantClient(host=SERVER_IP, port=6333, timeout=5)
        client.get_collections()
        return "✅ Qdrant 连接成功"
    except Exception as e:
        return f"❌ Qdrant 错误：{str(e)}"

def test_embeddings():
    """测试 Embeddings 推理服务是否可访问"""
    try:
        resp = requests.get(f"http://{SERVER_IP}:8081/health", timeout=5)
        if resp.status_code == 200:
            return "✅ Embeddings 服务正常"
        else:
            return "❌ Embeddings 服务异常"
    except Exception as e:
        return f"❌ Embeddings 错误：{str(e)}"

def test_mysql():
    """测试 MySQL 是否可访问"""
    try:
        conn = pymysql.connect(
            host=SERVER_IP,
            port=3306,
            user="root",
            password=MYSQL_PWD,
            database="test",
            connect_timeout=5
        )
        conn.close()
        return "✅ MySQL 连接成功"
    except Exception as e:
        return f"❌ MySQL 错误：{str(e)}"

if __name__ == "__main__":
    print("===== 容器连通性测试结果 =====")
    print(test_elasticsearch())
    print(test_kibana())
    print(test_qdrant())
    print(test_embeddings())
    print(test_mysql())
    print("==============================")