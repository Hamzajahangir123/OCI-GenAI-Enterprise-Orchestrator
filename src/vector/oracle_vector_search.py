import oracledb
from typing import List

class OracleVectorStore:
    """
    Integration with Oracle Database 23ai Vector Search.
    """
    def __init__(self, connection_details: dict):
        self.conn = oracledb.connect(**connection_details)

    def search(self, query_embedding: List[float], limit: int = 5) -> List[dict]:
        """
        Perform HNSW Vector Search using SQL.
        """
        cursor = self.conn.cursor()
        sql = """
            SELECT text_content, VECTOR_DISTANCE(embedding, :1, COSINE) as distance
            FROM enterprise_knowledge
            ORDER BY distance
            FETCH FIRST :2 ROWS ONLY
        """
        cursor.execute(sql, [query_embedding, limit])
        return [{"content": row[0], "score": row[1]} for row in cursor]
