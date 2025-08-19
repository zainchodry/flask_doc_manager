from flask import Flask
import os
from config import Config
from app.extenshions import *
from app.models import User
from flask_login import current_user


def create_app():
    app = Flask(__name__, template_folder=os.path.abspath('templates'))
    app.config.from_object(Config)

    db.init_app(app)
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


    from app.routes import main
    app.register_blueprint(main)


    @app.context_processor
    def inject_user():
        return dict(current_user = current_user)
    


    @login_manager.user_loader
    def user_loader(user_id):
        return User.query.get(int(user_id))
    
    login_manager.init_app(app)
    login_manager.login_view = "main.login"

    
    



    with app.app_context():
        db.create_all()


    return app