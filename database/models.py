# database/models.py

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship, backref
from database import Base

class Project(Base):
    __tablename__ = 'projects'

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, index=True)
    description = Column(String)
    status = Column(String)

    code_reviews = relationship('CodeReview', backref=backref('project', lazy=True))

class CodeReview(Base):
    __tablename__ = 'code_reviews'

    id = Column(Integer, primary_key=True)
    project_id = Column(Integer, ForeignKey('projects.id'))
    author = Column(String)
    comments = Column(String)
    status = Column(String)