from flask import Blueprint, request, jsonify
from app.status_code import HTTP_400_BAD_REQUEST, HTTP_201_CREATED, HTTP_500_INTERNAL_SERVER_ERROR, HTTP_200_OK
from app.Models.gallery import Gallery
from app.extension import db

gallery_bp = Blueprint('gallery', __name__, url_prefix='/api/v1/gallery')

@gallery_bp.route('/', methods=['POST'])
def create_gallery_item():
    data = request.json or {}
    title = data.get('title')
    image_url = data.get('image_url')

    if not title or not image_url:
        return jsonify({'error': 'Title and image URL are required'}), HTTP_400_BAD_REQUEST

    try:
        item = Gallery(title=title, image_url=image_url)
        db.session.add(item)
        db.session.commit()

        return jsonify({
            'message': 'Gallery item created successfully',
            'gallery': {'id': item.id, 'title': item.title, 'image_url': item.image_url}
        }), HTTP_201_CREATED

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), HTTP_500_INTERNAL_SERVER_ERROR

@gallery_bp.route('/', methods=['GET'])
def get_gallery():
    try:
        gallery_items = Gallery.query.all()
        return jsonify([
            {'id': item.id, 'title': item.title, 'image_url': item.image_url}
            for item in gallery_items
        ]), HTTP_200_OK
    except Exception as e:
        return jsonify({'error': str(e)}), HTTP_500_INTERNAL_SERVER_ERROR


@gallery_bp.route('/update/<int:gallery_id>', methods=['PUT'])
def update_gallery(gallery_id):
    gallery = Gallery.query.get_or_404(gallery_id)
    data = request.json or {}

    gallery.title = data.get('title', gallery.title)
    gallery.image_url = data.get('image_url', gallery.image_url)

    try:
        db.session.commit()
        return jsonify({'message': 'Gallery item updated successfully'}), HTTP_200_OK
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), HTTP_500_INTERNAL_SERVER_ERROR

@gallery_bp.route('/delete/<int:gallery_id>', methods=['DELETE'])
def delete_gallery(gallery_id):
    gallery = Gallery.query.get_or_404(gallery_id)
    try:
        db.session.delete(gallery)
        db.session.commit()
        return jsonify({'message': 'Gallery item deleted successfully'}), HTTP_200_OK
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), HTTP_500_INTERNAL_SERVER_ERROR
