import json
from fastapi import HTTPException
from datetime import datetime
from bson import ObjectId
from langchain_community.chat_message_histories import MongoDBChatMessageHistory
from src.config.mongodb_config import MongodbSettings
from src.lib.db.mongodb import mongo_connection
from src.modules.session_history.session_entities import ISession
from src.modules.session_history.session_model import Session
from  typing import List

class SessionRepository:
    def __init__(self):
        self.collection = mongo_connection.db.sessions

    def initialize_mongodb_chat(self, session_id):
        """Initialize MongoDB chat message history."""
        try:
            return MongoDBChatMessageHistory(
                connection_string=MongodbSettings.mongodb_url,
                database_name=MongodbSettings.db_name,
                collection_name="history",
                session_id=session_id,
            )
        except Exception as ex:
            print(f"[initialize_mongodb_chat] error: {ex}")
            raise


    def create_session(self, session_id, query , user_data)-> ISession | None:
        """Create a new session entry in the database."""
        try:
            session_data = {
                "session_id": session_id,
                "name": query,
                "email":user_data.email,
            }
            doc = Session(**session_data).model_dump(exclude_none=True, by_alias=True)
            result = self.collection.insert_one(doc)
            if result:
                session = self.collection.find_one({"session_id":session_id})
                return session
            return None
        except Exception as ex:
            print(f"[create_session] error: {ex}")

    def retrieve_sessions(self ,user_data) -> List[dict] | None:
        """Retrieve all available chat sessions."""
        try:
            sessions = mongo_connection.db["sessions"].find({"email":user_data.email},{"_id": 1, "session_id": 1, "name": 1}).sort(
                "created_at", -1)
            if sessions:
                return [
                    {
                        "id": str(session["_id"]),  # Convert ObjectId to string
                        "session_id": session["session_id"],
                        "name": session["name"]
                    }
                    for session in sessions
                ]
            return None
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))


    def retrieve_session_history(self, session_id: str):
        """Retrieve chat history for a given session."""
        try:
            history = mongo_connection.db["history"].find({"SessionId": session_id}).sort("_id", 1)
            result = []

            for msg in history:
                history_data = msg.get("History", {})
                if isinstance(history_data, str):
                    try:
                        history_data = json.loads(history_data)
                    except json.JSONDecodeError as e:
                        print(f"JSONDecodeError: {e}")
                        raise HTTPException(status_code=500, detail="Invalid JSON format in history data")

                role = history_data.get('type', 'unknown')
                content = history_data.get("data", {}).get("content", "")

                result.append({"type": role, "content": content})

            return result

        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    def load_chat_history(self, session_id):
        """Load previous chat messages."""
        try:
            previous_messages = self.retrieve_session_history(session_id)
            return [{"role": msg["type"], "content": msg["content"]} for msg in previous_messages]
        except Exception as ex:
            print(f"[load_chat_history] error: {ex}")
            raise

    def insert_session_history(self, session_id, query, full_response):
        """Insert a new chat message (user and AI response)."""
        try:
            session_history = self.initialize_mongodb_chat(session_id)
            session_history.add_user_message(query)
            session_history.add_ai_message(full_response)
        except Exception as ex:
            print(f"[insert_session_history] error: {ex}")
            raise
