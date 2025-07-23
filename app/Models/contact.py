from app.extension import db

class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    subject = db.Column(db.String(150))
    message = db.Column(db.Text, nullable=False)
    date_sent = db.Column(db.DateTime, server_default=db.func.now())


    def __init__(self, name, email, subject,message):
        self.name = name
        self.email = email
        self.subject = subject
        self.message = message