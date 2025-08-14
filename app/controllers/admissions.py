from flask import Blueprint, request, jsonify
from app.Models.admissions import AdmissionsContent
from app.extension import db

admissions_bp = Blueprint('admissions_bp', __name__)

# GET admissions page content
@admissions_bp.route('/admissions', methods=['GET'])
def get_admissions_content():
    content = AdmissionsContent.query.first()
    if not content:
        return jsonify({"message": "No content found"}), 404
    return jsonify({
        "intro_text": content.intro_text,
        "requirements": content.requirements,
        "procedure": content.procedure,
        "fees_info": content.fees_info,
        "form_url": content.form_url
    })

# POST create admissions page content
@admissions_bp.route('/admissions', methods=['POST'])
def create_admissions_content():
    if AdmissionsContent.query.first():
        return jsonify({"message": "Content already exists. Use PUT to update."}), 400

    data = request.json
    content = AdmissionsContent(
        intro_text=data.get('intro_text'),
        requirements=data.get('requirements'),
        procedure=data.get('procedure'),
        fees_info=data.get('fees_info'),
        form_url=data.get('form_url')
    )
    db.session.add(content)
    db.session.commit()
    return jsonify({"message": "Admissions content created successfully"})

# PUT update admissions page content
@admissions_bp.route('/admissions', methods=['PUT'])
def update_admissions_content():
    content = AdmissionsContent.query.first()
    if not content:
        return jsonify({"message": "No content found"}), 404

    data = request.json
    content.intro_text = data.get('intro_text', content.intro_text)
    content.requirements = data.get('requirements', content.requirements)
    content.procedure = data.get('procedure', content.procedure)
    content.fees_info = data.get('fees_info', content.fees_info)
    content.form_url = data.get('form_url', content.form_url)
    
    db.session.commit()
    return jsonify({"message": "Admissions content updated successfully"})
