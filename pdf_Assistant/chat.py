from phi.assistant import Assistant
from phi.storage.assistant.postgres import PgAssistantStorage
from knowledge import load_pdf_knowledge, db_url

def get_assistant(pdf_source: str, user: str = "user", session_id: str = None):
    kb = load_pdf_knowledge(pdf_source, collection="pdf_collection")
    storage = PgAssistantStorage(table_name="assistant_chat", db_url=db_url)
    
    assistant = Assistant(
        run_id=session_id,
        user_id=user,
        knowledge_base=kb,
        storage=storage,
        read_chat_history=True,
        search_knowledge=True,
        show_tool_calls=True,
    )
    return assistant
