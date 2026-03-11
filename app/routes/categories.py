"""Category routes"""
from flask import Blueprint, jsonify
from app.models import Category

bp = Blueprint('categories', __name__)

@bp.route('/', methods=['GET'])
def get_categories():
    categories = Category.query.all()
    return jsonify([c.to_dict() for c in categories])
