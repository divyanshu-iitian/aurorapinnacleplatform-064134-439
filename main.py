from flask import Flask, request, jsonify
from core.engine import generate_code, improve_code, write_code_to_file
from models.nn_model import NnModel
from utils.helpers import handle_errors, validate_input

app = Flask(__name__)

@app.route('/generate_code', methods=['POST'])
@handle_errors
def generate_code_endpoint():
    data = request.get_json()
    task_description = data.get('task_description')
    project_context = data.get('project_context')
    
    if not validate_input(task_description, project_context):
        return jsonify({'error': 'Invalid input'}), 400
    
    code_snippet = generate_code(task_description, project_context)
    return jsonify({'code_snippet': code_snippet})

@app.route('/improve_code', methods=['POST'])
@handle_errors
def improve_code_endpoint():
    data = request.get_json()
    code_snippet = data.get('code_snippet')
    feedback = data.get('feedback')
    
    if not validate_input(code_snippet, feedback):
        return jsonify({'error': 'Invalid input'}), 400
    
    improved_code = improve_code(code_snippet, feedback)
    return jsonify({'improved_code': improved_code})

@app.route('/write_code', methods=['POST'])
@handle_errors
def write_code_endpoint():
    data = request.get_json()
    code_snippet = data.get('code_snippet')
    file_path = data.get('file_path')
    
    if not validate_input(code_snippet, file_path):
        return jsonify({'error': 'Invalid input'}), 400
    
    write_code_to_file(code_snippet, file_path)
    return jsonify({'status': 'success'})

@app.route('/train_model', methods=['POST'])
@handle_errors
def train_model_endpoint():
    data = request.get_json()
    dataset_path = data.get('dataset_path')
    
    if not validate_input(dataset_path):
        return jsonify({'error': 'Invalid input'}), 400
    
    model = NnModel()
    model.train(dataset_path)
    return jsonify({'status': 'success'})

@app.route('/predict_defects', methods=['POST'])
@handle_errors
def predict_defects_endpoint():
    data = request.get_json()
    code_snippet = data.get('code_snippet')
    
    if not validate_input(code_snippet):
        return jsonify({'error': 'Invalid input'}), 400
    
    model = NnModel()
    defects = model.predict_defects(code_snippet)
    return jsonify({'defects': defects})

if __name__ == '__main__':
    app.run(debug=True)