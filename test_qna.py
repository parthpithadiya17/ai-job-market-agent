from app.db.database import SessionLocal

from app.agents.qna import answer_question

db = SessionLocal()

answer = answer_question(db,"What AI skills are companies hiring for?")

print()
print(answer)