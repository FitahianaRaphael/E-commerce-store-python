"""Cart routes"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import CartItem, Product

bp = Blueprint('cart', __name__)

@bp.route('/', methods=['GET'])
@jwt_required()
def get_cart():
    user_id = get_jwt_identity()
    items = CartItem.query.filter_by(user_id=user_id).all()
    total = sum(item.product.price * item.quantity for item in items if item.product)
    return jsonify({'items': [i.to_dict() for i in items], 'total': float(total)})

@bp.route('/add', methods=['POST'])
@jwt_required()
def add_to_cart():
    user_id = get_jwt_identity()
    data = request.get_json()
    product = Product.query.get_or_404(data['product_id'])
    
    item = CartItem.query.filter_by(user_id=user_id, product_id=product.id).first()
    if item:
        item.quantity += data.get('quantity', 1)
    else:
        item = CartItem(user_id=user_id, product_id=product.id, quantity=data.get('quantity', 1))
        db.session.add(item)
    
    db.session.commit()
    return jsonify(item.to_dict()), 201

@bp.route('/<int:item_id>', methods=['DELETE'])
@jwt_required()
def remove_from_cart(item_id):
    user_id = get_jwt_identity()
    item = CartItem.query.filter_by(id=item_id, user_id=user_id).first_or_404()
    db.session.delete(item)
    db.session.commit()
    return jsonify({'message': 'Item removed'})
