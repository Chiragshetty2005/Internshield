from flask import Flask, request, jsonify
from flask_cors import CORS
from routes.internship_routes import internship_bp
from config.db_config import init_db

app = Flask(__name__)
CORS(app)

# Register blueprints
app.register_blueprint(internship_bp, url_prefix='/api')

# Initialize database
init_db()

@app.route('/')
def health_check():
    return jsonify({"status": "InternShield API is running", "version": "1.0.0"})

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)