"""Order routes"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Order, OrderItem, CartItem
import secrets

bp = Blueprint('orders', __name__)

@bp.route('/', methods=['POST'])
@jwt_required()
def create_order():
    user_id = get_jwt_identity()
    data = request.get_json()
    cart_items = CartItem.query.filter_by(user_id=user_id).all()
    
    if not cart_items:
        return jsonify({'error': 'Cart is empty'}), 400
    
    subtotal = sum(item.product.price * item.quantity for item in cart_items)
    shipping = 5.99 if subtotal < 50 else 0
    tax = subtotal * 0.20
    total = subtotal + shipping + tax
    
    order = Order(
        order_number='ORD-' + secrets.token_hex(6).upper(),
        user_id=user_id,
        subtotal=subtotal,
        tax=tax,
        shipping_cost=shipping,
        total=total,
        **data['shipping_address']
    )
    db.session.add(order)
    db.session.flush()
    
    for item in cart_items:
        order_item = OrderItem(
            order_id=order.id,
            product_id=item.product_id,
            product_name=item.product.name,
            product_sku=item.product.sku,
            quantity=item.quantity,
            price=item.product.price,
            subtotal=item.product.price * item.quantity
        )
        db.session.add(order_item)
        db.session.delete(item)
    
    db.session.commit()
    return jsonify(order.to_dict()), 201

@bp.route('/', methods=['GET'])
@jwt_required()
def get_orders():
    user_id = get_jwt_identity()
    orders = Order.query.filter_by(user_id=user_id).order_by(Order.created_at.desc()).all()
    return jsonify([o.to_dict() for o in orders])

@bp.route('/<int:order_id>', methods=['GET'])
@jwt_required()
def get_order(order_id):
    user_id = get_jwt_identity()
    order = Order.query.filter_by(id=order_id, user_id=user_id).first_or_404()
    return jsonify(order.to_dict())
