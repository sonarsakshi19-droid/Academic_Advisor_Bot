from flask import Flask
from flask_login import LoginManager
import mysql.connector
from config import Config

login_manager = LoginManager()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    login_manager.init_app(app)
    login_manager.login_view = 'login'

    # Database connection
    def get_db():
        return mysql.connector.connect(
            host=app.config['MYSQL_HOST'],
            user=app.config['MYSQL_USER'],
            password=app.config['MYSQL_PASSWORD'],
            database=app.config['MYSQL_DB']
        )

    app.get_db = get_db

    from app.routes import bp
    app.register_blueprint(bp)

    return app