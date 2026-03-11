"""Wishlist routes"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Wishlist

bp = Blueprint('wishlist', __name__)

@bp.route('/', methods=['GET'])
@jwt_required()
def get_wishlist():
    user_id = get_jwt_identity()
    items = Wishlist.query.filter_by(user_id=user_id).all()
    return jsonify([i.to_dict() for i in items])

@bp.route('/add', methods=['POST'])
@jwt_required()
def add_to_wishlist():
    user_id = get_jwt_identity()
    data = request.get_json()
    
    existing = Wishlist.query.filter_by(user_id=user_id, product_id=data['product_id']).first()
    if existing:
        return jsonify({'message': 'Already in wishlist'}), 200
    
    item = Wishlist(user_id=user_id, product_id=data['product_id'])
    db.session.add(item)
    db.session.commit()
    return jsonify(item.to_dict()), 201

@bp.route('/<int:product_id>', methods=['DELETE'])
@jwt_required()
def remove_from_wishlist(product_id):
    user_id = get_jwt_identity()
    item = Wishlist.query.filter_by(user_id=user_id, product_id=product_id).first_or_404()
    db.session.delete(item)
    db.session.commit()
    return jsonify({'message': 'Removed from wishlist'})
