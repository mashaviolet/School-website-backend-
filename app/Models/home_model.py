# app/models/home.py
from app.extension import db

class HomeContent(db.Model):
    __tablename__ = 'home_content'
    
    id = db.Column(db.Integer, primary_key=True)
    headline = db.Column(db.String(255), nullable=False)
    intro_text = db.Column(db.Text, nullable=False)
    image_url = db.Column(db.String(255), nullable=True)  # hero image or slider image
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, onupdate=db.func.now())



def __init__(self, headline, into_text, image_url,):
        self.headline = headline
        self.into_text = into_text
        self.image_url = image_url
        