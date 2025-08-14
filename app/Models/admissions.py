from app.extension import db

class AdmissionsContent(db.Model):
    __tablename__ = 'admissions_content'
    
    id = db.Column(db.Integer, primary_key=True)
    intro_text = db.Column(db.Text, nullable=False)
    requirements = db.Column(db.Text, nullable=True)  # Can store as plain text or bullet points
    procedure = db.Column(db.Text, nullable=True)
    fees_info = db.Column(db.Text, nullable=True)
    form_url = db.Column(db.String(255), nullable=True)  # Link to PDF form if available
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, onupdate=db.func.now())
