import os

from sqlalchemy import Column, String, Integer
from flask_sqlalchemy import SQLAlchemy


def build_database_path():
    database_url = os.getenv('DATABASE_URL')
    if database_url:
        return database_url

    database_name = os.getenv('DB_NAME', 'trivia')
    database_user = os.getenv('DB_USER', os.getenv('USER', 'postgres'))
    database_password = os.getenv('DB_PASSWORD', '')
    database_host = os.getenv('DB_HOST', 'localhost')
    database_port = os.getenv('DB_PORT', '5432')

    credentials = database_user
    if database_password:
        credentials = f'{database_user}:{database_password}'

    return f'postgresql://{credentials}@{database_host}:{database_port}/{database_name}'


database_path = build_database_path()

db = SQLAlchemy()

"""
setup_db(app)
    binds a flask application and a SQLAlchemy service
"""
def setup_db(app, database_path=database_path):
    app.config['SQLALCHEMY_DATABASE_URI'] = database_path
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    db.init_app(app)

"""
Question
"""
class Question(db.Model):
    __tablename__ = 'questions'

    id = Column(Integer, primary_key=True)
    question = Column(String, nullable=False)
    answer = Column(String, nullable=False)
    category = Column(Integer, nullable=False)
    difficulty = Column(Integer, nullable=False)

    def __init__(self, question, answer, category, difficulty):
        self.question = question
        self.answer = answer
        self.category = category
        self.difficulty = difficulty

    def insert(self):
        db.session.add(self)
        db.session.commit()

    def update(self):
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()

    def format(self):
        return {
            'id': self.id,
            'question': self.question,
            'answer': self.answer,
            'category': self.category,
            'difficulty': self.difficulty
        }

"""
Category
"""
class Category(db.Model):
    __tablename__ = 'categories'

    id = Column(Integer, primary_key=True)
    type = Column(String, nullable=False)

    def __init__(self, type):
        self.type = type

    def format(self):
        return {
            'id': self.id,
            'type': self.type
        }
