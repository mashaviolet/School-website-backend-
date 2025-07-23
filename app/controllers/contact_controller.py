from flask import Blueprint, request, jsonify
from app.status_code import HTTP_400_BAD_REQUEST, HTTP_201_CREATED, HTTP_500_INTERNAL_SERVER_ERROR, HTTP_200_OK
from app.Models.contact import Contact
from app.extension import db

contact_bp = Blueprint('contact', __name__, url_prefix='/api/v1/contact')

@contact_bp.route('/', methods=['POST'])
def create_message():
    data = request.json or {}
    name = data.get('name')
    email = data.get('email')
    subject = data.get('subject')
    message = data.get('message')

    if not name or not email or not subject or not message:
        return jsonify({'error': 'Name, email, subject and message are required'}), HTTP_400_BAD_REQUEST

    try:
        new_message = Contact(name=name, email=email, subject=subject, message=message)
        db.session.add(new_message)
        db.session.commit()

        return jsonify({
            'message': 'Message sent successfully',
            'contact': {'id': new_message.id, 'name': new_message.name}
        }), HTTP_201_CREATED

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), HTTP_500_INTERNAL_SERVER_ERROR

@contact_bp.route('/', methods=['GET'])
def get_messages():
    try:
        messages = Contact.query.all()
        return jsonify([
            {'id': m.id, 'name': m.name, 'email': m.email, 'subject': m.subject, 'message': m.message}
            for m in messages
        ]), HTTP_200_OK
    except Exception as e:
        return jsonify({'error': str(e)}), HTTP_500_INTERNAL_SERVER_ERROR
