import os
import psycopg2
from motor.motor_asyncio import AsyncIOMotorClient

class DatabaseManager:
    def __init__(self):
        self.pg_conn = psycopg2.connect(os.getenv('DATABASE_URL'))
        self.mongo_client = AsyncIOMotorClient(os.getenv('MONGODB_URL'))
        self.db = self.mongo_client.neura

    def init_tables(self):
        with self.pg_conn.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(255),
                    email VARCHAR(255) UNIQUE,
                    level VARCHAR(50) DEFAULT 'intermediate'
                );
                CREATE TABLE IF NOT EXISTS learning_sessions (
                    id SERIAL PRIMARY KEY,
                    user_id INTEGER REFERENCES users(id),
                    start_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    end_time TIMESTAMP
                );
                CREATE TABLE IF NOT EXISTS progress (
                    id SERIAL PRIMARY KEY,
                    session_id INTEGER REFERENCES learning_sessions(id),
                    topic VARCHAR(255),
                    status VARCHAR(50)
                );
                CREATE TABLE IF NOT EXISTS scores (
                    id SERIAL PRIMARY KEY,
                    progress_id INTEGER REFERENCES progress(id),
                    score INTEGER,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)
            self.pg_conn.commit()

    async def save_explanation(self, topic, level, content):
        await self.db.explanations.insert_one({
            "topic": topic,
            "level": level,
            "content": content,
            "timestamp": datetime.utcnow()
        })

    async def save_reflection(self, session_id, feedback, new_level, strategy):
        await self.db.reflections.insert_one({
            "session_id": session_id,
            "feedback": feedback,
            "new_level": new_level,
            "strategy": strategy,
            "timestamp": datetime.utcnow()
        })

    async def log_conversation(self, user_id, message, response):
        await self.db.conversation_logs.insert_one({
            "user_id": user_id,
            "message": message,
            "response": response,
            "timestamp": datetime.utcnow()
        })