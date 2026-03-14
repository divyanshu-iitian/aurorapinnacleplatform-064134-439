import pytest
from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/api/project', methods=['POST'])
def create_project():
    data = request.get_json()
    if not data or 'name' not in data:
        return jsonify({'error': 'Name is required'}), 400
    project_id = create_project_logic(data)
    return jsonify({'project_id': project_id}), 201

@app.route('/api/project/<int:project_id>', methods=['GET'])
def get_project(project_id):
    project = get_project_by_id(project_id)
    if not project:
        return jsonify({'error': 'Project not found'}), 404
    return jsonify(project)

@app.route('/api/project/<int:project_id>', methods=['PUT'])
def update_project(project_id):
    data = request.get_json()
    if not data or 'name' not in data:
        return jsonify({'error': 'Name is required'}), 400
    updated_project = update_project_logic(project_id, data)
    if not updated_project:
        return jsonify({'error': 'Project not found'}), 404
    return jsonify(updated_project), 200

@app.route('/api/project/<int:project_id>', methods=['DELETE'])
def delete_project(project_id):
    deleted = delete_project_logic(project_id)
    if not deleted:
        return jsonify({'error': 'Project not found'}), 404
    return jsonify({'message': 'Project deleted'}), 200

def create_project_logic(data):
    # Logic to create a project
    return 12345  # Example project ID

def get_project_by_id(project_id):
    # Logic to get a project by ID
    return {'id': 12345, 'name': 'Sample Project'}  # Example project

def update_project_logic(project_id, data):
    # Logic to update a project
    return {'id': project_id, 'name': data['name']}  # Updated project

def delete_project_logic(project_id):
    # Logic to delete a project
    return True  # Successfully deleted