from flask import Flask
from app.extension import db, jwt, bcrypt, migrate
from app.Models import admin, newsandevents, gallery, contact,auth_model
from app.controllers.auth_controller import auth_bp
from app.controllers.newsandevents_contoller import news_bp
from app.controllers.contact_controller import contact_bp
from app.controllers.gallery_controller import gallery_bp
def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')


    
    db.init_app(app)
    migrate.init_app(app,db)
    jwt.init_app(app)
    bcrypt.init_app(app)

    app.register_blueprint(auth_bp)
    app.register_blueprint(news_bp)
    app.register_blueprint(gallery_bp)
    app.register_blueprint(contact_bp)

    return app
