from kelulusan import Kelulusan   
from flask import Flask, request, jsonify, render_template
import pandas as pd

app = Flask(__name__)
ALLOWED_EXTENSIONS = {'csv'}
kelulusan = Kelulusan

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'message': 'No file part'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'message': 'No selected file'}), 400
    if file and allowed_file(file.filename):
        try:
            data = pd.read_csv(file)
            predictDT = kelulusan.decisionTree(data)
            predictKNN = kelulusan.knn(data)
            predictLR = kelulusan.lr(data)
            
            # Convert memory to KB for better readability
            response = {
                'decision': {
                    **predictDT,
                    'memory': predictDT['memory'] / 1024  # Convert to KB
                },
                'knn': {
                    **predictKNN,
                    'memory': predictKNN['memory'] / 1024  # Convert to KB
                },
                'linear_regresion': {
                    **predictLR,
                    'memory': predictLR['memory'] / 1024  # Convert to KB
                }
            }
            
            return jsonify(response), 200
        except Exception as e:
            return jsonify({'message': f'Error processing file: {str(e)}'}), 500
    else:
        return jsonify({'message': 'Invalid file type. Only CSV files are allowed.'}), 400

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
