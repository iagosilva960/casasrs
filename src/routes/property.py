from flask import Blueprint, request, jsonify
from src.models.user import db
from src.models.property import Property

property_bp = Blueprint("property_bp", __name__)

@property_bp.route("/properties", methods=["POST"])
def add_property():
    data = request.get_json()
    new_property = Property(
        address=data["address"],
        city=data["city"],
        state=data["state"],
        zip_code=data.get("zip_code"),
        price=data["price"],
        status=data["status"],
        property_type=data["property_type"],
    )
    db.session.add(new_property)
    db.session.commit()
    return jsonify({"message": "Property added successfully!"}), 201

@property_bp.route("/properties", methods=["GET"])
def get_properties():
    properties = Property.query.all()
    output = []
    for property in properties:
        output.append({
            "id": property.id,
            "address": property.address,
            "city": property.city,
            "state": property.state,
            "zip_code": property.zip_code,
            "price": property.price,
            "status": property.status,
            "property_type": property.property_type,
        })
    return jsonify({"properties": output})

