import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # MySQL — support port custom untuk Aiven
    MYSQL_HOST     = os.getenv('MYSQL_HOST',     'localhost')
    MYSQL_USER     = os.getenv('MYSQL_USER',     'root')
    MYSQL_PASSWORD = os.getenv('MYSQL_PASSWORD', '')
    MYSQL_DB       = os.getenv('MYSQL_DB',       'quiz')
    MYSQL_PORT     = int(os.getenv('MYSQL_PORT', 3306))
    MYSQL_CURSORCLASS = 'DictCursor'

    SECRET_KEY = os.getenv('SECRET_KEY', 'quizml-secret-key-2024')
    DEBUG      = os.getenv('FLASK_DEBUG', 'False') == 'True'

    KMEANS_N_CLUSTERS   = 3
    KMEANS_RANDOM_STATE = 42
