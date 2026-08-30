from sqlalchemy import Integer, String, Boolean, Column, ForeignKey
from src.utils.db import Base

class TaskModel(Base):
    __tablename__ = "user_tasks"

    id = Column(Integer, primary_key=True)
    title = Column(String(100))
    description = Column(String(255))
    is_completed = Column(Boolean, default=False)

    user_id = Column(Integer, ForeignKey("users_table.id", ondelete="CASCADE"))