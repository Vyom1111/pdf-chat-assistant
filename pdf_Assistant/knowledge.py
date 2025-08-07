import os
from phi.knowledge.pdf import PDFKnowledgeBase, PDFUrlKnowledgeBase
from phi.vectordb.pgvector import PgVector2
from phi.embedder.sentence_transformer import SentenceTransformerEmbedder
from dotenv import load_dotenv

load_dotenv()
db_url = os.getenv("DB_URL")

embedder = SentenceTransformerEmbedder(model_name="BAAI/bge-base-en")

def load_pdf_knowledge(source: str, collection: str = "pdf_data"):
    if source.startswith("http://") or source.startswith("https://"):
        kb = PDFUrlKnowledgeBase(
            urls=[source],
            vector_db=PgVector2(collection=collection, db_url=db_url),
            embedder=embedder,
        )
    else:
        kb = PDFKnowledgeBase(
            paths=[source],
            vector_db=PgVector2(collection=collection, db_url=db_url),
            embedder=embedder,
        )
    kb.load()
    return kb
