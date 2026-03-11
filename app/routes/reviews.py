"""Review routes"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Review, Order, OrderItem

bp = Blueprint('reviews', __name__)

@bp.route('/', methods=['POST'])
@jwt_required()
def create_review():
    user_id = get_jwt_identity()
    data = request.get_json()
    
    existing = Review.query.filter_by(user_id=user_id, product_id=data['product_id']).first()
    if existing:
        return jsonify({'error': 'Already reviewed'}), 400
    
    # Check verified purchase
    verified = db.session.query(OrderItem).join(Order).filter(
        Order.user_id == user_id,
        OrderItem.product_id == data['product_id']
    ).first() is not None
    
    review = Review(
        user_id=user_id,
        product_id=data['product_id'],
        rating=data['rating'],
        title=data.get('title'),
        comment=data.get('comment'),
        verified_purchase=verified
    )
    db.session.add(review)
    db.session.commit()
    return jsonify(review.to_dict()), 201
