from flask import Blueprint, request, jsonify
from src.models.user import db
from src.models.client import Client

client_bp = Blueprint('client_bp', __name__)

@client_bp.route('/clients', methods=['POST'])
def add_client():
    data = request.get_json()
    new_client = Client(name=data['name'], email=data['email'], phone=data.get('phone'))
    db.session.add(new_client)
    db.session.commit()
    return jsonify({'message': 'Client added successfully!'}), 201

@client_bp.route('/clients', methods=['GET'])
def get_clients():
    clients = Client.query.all()
    output = []
    for client in clients:
        output.append({'id': client.id, 'name': client.name, 'email': client.email, 'phone': client.phone})
    return jsonify({'clients': output})

