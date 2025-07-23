from flask import Blueprint, request, jsonify
from app.Models.auth_model import User
from app.extension import db
from app.status_code import HTTP_400_BAD_REQUEST, HTTP_201_CREATED, HTTP_500_INTERNAL_SERVER_ERROR, HTTP_200_OK

auth_bp = Blueprint('auth', __name__, url_prefix='/api/v1/auth')

@auth_bp.route('/register', methods=['POST'])
def register_user():
    data = request.json or {}
    username = data.get('username')
    password = data.get('password')
    email = data.get('email')
    contact = data.get('contact')

    if not username or not password or not contact or not email:
        return jsonify({'error': 'Username, password,contact and email are required'}), HTTP_400_BAD_REQUEST

    try:
        user = User(username=username, password=password, email=email, contact=contact)
        db.session.add(user)
        db.session.commit()

        return jsonify({
            'message': 'User registered successfully',
            'user': {'id': user.id, 'username': user.username}
        }), HTTP_201_CREATED

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), HTTP_500_INTERNAL_SERVER_ERROR

@auth_bp.route('/users', methods=['GET'])
def get_all_users():
    try:
        users = User.query.all()
        return jsonify([
            {'id': u.id, 'username': u.username, 'email': u.email}
            for u in users
        ]), HTTP_200_OK
    except Exception as e:
        return jsonify({'error': str(e)}), HTTP_500_INTERNAL_SERVER_ERROR
