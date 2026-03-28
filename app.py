"""
NetSentinel Backend - ML Model API
Connects trained NSL-KDD model with frontend anomaly detection dashboard
"""

from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import joblib
import numpy as np
import pandas as pd
import os
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)  # Enable CORS for frontend requests

# Load model and scaler
MODEL_PATH = 'trained/model.pkl'
SCALER_PATH = 'trained/scaler.pkl'
COLUMNS_PATH = 'trained/columns.pkl'

try:
    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    columns = joblib.load(COLUMNS_PATH)
    logger.info("✓ Model, scaler, and columns loaded successfully")
except Exception as e:
    logger.error(f"✗ Failed to load model, scaler, or columns: {str(e)}")
    model = None
    scaler = None
    columns = None

# NSL-KDD feature names (complete list)
# These are the features the model was trained on
FEATURE_NAMES = [
    'duration', 'protocol_type', 'service', 'flag', 'src_bytes', 'dst_bytes',
    'land', 'wrong_fragment', 'urgent', 'hot', 'num_failed_logins', 'logged_in',
    'num_compromised', 'root_shell', 'su_attempted', 'num_root', 
    'num_file_creations', 'num_shells', 'num_access_files', 'num_outbound_cmds',
    'is_host_login', 'is_guest_login', 'count', 'srv_count', 'serror_rate',
    'srv_serror_rate', 'rerror_rate', 'srv_rerror_rate', 'same_srv_rate',
    'diff_srv_rate', 'srv_diff_host_rate', 'dst_host_count', 'dst_host_srv_count',
    'dst_host_same_srv_rate', 'dst_host_diff_srv_rate', 'dst_host_same_src_port_rate',
    'dst_host_srv_diff_host_rate', 'dst_host_serror_rate', 'dst_host_srv_serror_rate',
    'dst_host_rerror_rate', 'dst_host_srv_rerror_rate'
]

# Protocol type encoding (NSL-KDD standard)
PROTOCOL_ENCODING = {
    'tcp': 0,
    'TCP': 0,
    'udp': 1,
    'UDP': 1,
    'icmp': 2,
    'ICMP': 2
}

# Service encoding (common services in NSL-KDD)
SERVICE_ENCODING = {
    'http': 0, 'HTTP': 0,
    'smtp': 1, 'SMTP': 1,
    'ftp': 2, 'FTP': 2,
    'ssh': 3, 'SSH': 3,
    'domain_u': 4, 'other': 5, 'ssl': 6,
    'telnet': 7, 'finger': 8, 'auth': 9,
    'pop_3': 10, 'nntp': 11, 'imap4': 12,
    'echo': 13, 'discard': 14, 'sunrpc': 15,
    'exec': 16, 'netbios_ssn': 17, 'netbios_dgm': 18,
    'netbios_ns': 19, 'login': 20, 'x11': 21,
    'klogin': 22, 'kshell': 23
}

# Flag encoding
FLAG_ENCODING = {
    'OTH': 0, 'REJ': 1, 'RSTO': 2, 'RSTOS0': 3, 'RSTR': 4,
    'S0': 5, 'S1': 6, 'S2': 7, 'S3': 8, 'SF': 9, 'SH': 10
}


def prepare_features(duration, protocol_type, service, src_bytes, dst_bytes):
    """
    Prepare features for model prediction
    Converts raw input to feature vector matching model training
    """
    try:
        # Create feature dictionary with default values
        features = {}
        
        # Set provided features
        features['duration'] = float(duration) if duration else 0
        features['protocol_type'] = PROTOCOL_ENCODING.get(str(protocol_type).lower(), 0)
        features['service'] = SERVICE_ENCODING.get(str(service).lower(), 5)  # default to 'other'
        features['src_bytes'] = float(src_bytes) if src_bytes else 0
        features['dst_bytes'] = float(dst_bytes) if dst_bytes else 0
        
        # Set default values for other features (these help the model context)
        features['flag'] = FLAG_ENCODING.get('SF', 9)  # Normal flag
        features['land'] = 0
        features['wrong_fragment'] = 0
        features['urgent'] = 0
        features['hot'] = 0
        features['num_failed_logins'] = 0
        features['logged_in'] = 1
        features['num_compromised'] = 0
        features['root_shell'] = 0
        features['su_attempted'] = 0
        features['num_root'] = 0
        features['num_file_creations'] = 0
        features['num_shells'] = 0
        features['num_access_files'] = 0
        features['num_outbound_cmds'] = 0
        features['is_host_login'] = 0
        features['is_guest_login'] = 0
        features['count'] = 20  # Average connection count
        features['srv_count'] = 15  # Average service count
        features['serror_rate'] = 0.0
        features['srv_serror_rate'] = 0.0
        features['rerror_rate'] = 0.0
        features['srv_rerror_rate'] = 0.0
        features['same_srv_rate'] = 0.8
        features['diff_srv_rate'] = 0.2
        features['srv_diff_host_rate'] = 0.1
        features['dst_host_count'] = 200
        features['dst_host_srv_count'] = 150
        features['dst_host_same_srv_rate'] = 0.8
        features['dst_host_diff_srv_rate'] = 0.15
        features['dst_host_same_src_port_rate'] = 0.1
        features['dst_host_srv_diff_host_rate'] = 0.05
        features['dst_host_serror_rate'] = 0.0
        features['dst_host_srv_serror_rate'] = 0.0
        features['dst_host_rerror_rate'] = 0.0
        features['dst_host_srv_rerror_rate'] = 0.0
        
        # Create feature vector in correct order
        feature_vector = np.array([features[name] for name in FEATURE_NAMES]).reshape(1, -1)
        
        return feature_vector, features
    
    except Exception as e:
        logger.error(f"Error preparing features: {str(e)}")
        raise ValueError(f"Feature preparation failed: {str(e)}")


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'model_loaded': model is not None,
        'scaler_loaded': scaler is not None
    }), 200


@app.route('/api/predict', methods=['POST'])
def predict():
    """
    Main prediction endpoint
    Accepts JSON with traffic parameters and returns anomaly prediction
    
    Input JSON format:
    {
        "duration": 240,
        "protocol_type": "TCP",
        "service": "HTTP",
        "src_bytes": 4520,
        "dst_bytes": 1024
    }
    
    Response:
    {
        "prediction": "Normal Traffic" / "Attack Detected",
        "confidence": 0.92,
        "probability": [0.92, 0.08],
        "timestamp": "2026-03-21T16:22:05.123456",
        "features_used": {...}
    }
    """
    try:
        # Check if model is loaded
        if model is None or scaler is None or columns is None:
            return jsonify({
                'error': 'Model not loaded',
                'message': 'Please ensure model.pkl, scaler.pkl, and columns.pkl are in the trained/ directory'
            }), 503
        
        # Get JSON data
        data = request.get_json()
        
        if not data:
            return jsonify({
                'error': 'Invalid request',
                'message': 'Please send JSON data with traffic parameters'
            }), 400
        
        # Extract required fields
        duration = data.get('duration')
        protocol_type = data.get('protocol_type')
        service = data.get('service')
        src_bytes = data.get('src_bytes')
        dst_bytes = data.get('dst_bytes')
        
        # Validate required fields
        if protocol_type is None or service is None:
            return jsonify({
                'error': 'Missing required fields',
                'message': 'Required: duration, protocol_type, service, src_bytes, dst_bytes',
                'received': list(data.keys())
            }), 400
        
        # Prepare features
        feature_vector, features_dict = prepare_features(
            duration, protocol_type, service, src_bytes, dst_bytes
        )
        
        # Create DataFrame from features
        input_df = pd.DataFrame(features_dict, index=[0])
        
        # Reindex using loaded columns, filling missing values with 0
        input_df = input_df.reindex(columns=columns, fill_value=0)
        
        # Scale features
        scaled_features = scaler.transform(input_df)
        
        # Make prediction
        prediction = model.predict(scaled_features)[0]
        
        # Get prediction probability
        if hasattr(model, 'predict_proba'):
            probability = model.predict_proba(scaled_features)[0]
            confidence = float(max(probability))
        else:
            probability = [0.0, 0.0]
            confidence = 0.0
        
        # Determine prediction label
        prediction_label = "Normal Traffic" if prediction == 0 else "Attack Detected"
        
        # Log prediction
        logger.info(f"Prediction: {prediction_label} | Confidence: {confidence:.2%} | "
                   f"Duration: {duration}ms | Protocol: {protocol_type} | Service: {service}")
        
        # Return response
        return jsonify({
            'prediction': prediction_label,
            'prediction_code': int(prediction),
            'confidence': round(float(confidence), 4),
            'probability': {
                'normal': round(float(probability[0]), 4),
                'attack': round(float(probability[1]), 4)
            },
            'timestamp': datetime.now().isoformat(),
            'input_parameters': {
                'duration': duration,
                'protocol_type': protocol_type,
                'service': service,
                'src_bytes': src_bytes,
                'dst_bytes': dst_bytes
            },
            'threat_level': 'Low' if prediction == 0 else 'High'
        }), 200
    
    except ValueError as e:
        logger.error(f"Validation error: {str(e)}")
        return jsonify({
            'error': 'Validation error',
            'message': str(e)
        }), 400
    
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        return jsonify({
            'error': 'Prediction failed',
            'message': str(e)
        }), 500


@app.route('/api/model-info', methods=['GET'])
def model_info():
    """Get information about the loaded model"""
    try:
        return jsonify({
            'model_name': 'NSL-KDD Anomaly Detection Model',
            'version': '1.0',
            'dataset': 'NSL-KDD',
            'features': len(FEATURE_NAMES),
            'feature_names': FEATURE_NAMES,
            'protocols': list(PROTOCOL_ENCODING.keys()),
            'services': list(SERVICE_ENCODING.keys()),
            'classes': {
                0: 'Normal Traffic',
                1: 'Attack Detected'
            },
            'model_type': type(model).__name__ if model else 'Not loaded'
        }), 200
    except Exception as e:
        return jsonify({
            'error': 'Failed to get model info',
            'message': str(e)
        }), 500


@app.route('/', methods=['GET'])
def home():
    """Serve the dashboard HTML file"""
    return send_file('dashboard.html')


@app.route('/<path:filename>', methods=['GET'])
def serve_static(filename):
    """Serve static files (CSS, JS, etc)"""
    try:
        return send_file(filename)
    except:
        return jsonify({'error': 'File not found'}), 404


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        'error': 'Not found',
        'message': 'The requested endpoint does not exist',
        'available_endpoints': ['/api/health', '/api/predict', '/api/model-info', '/']
    }), 404


@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return jsonify({
        'error': 'Internal server error',
        'message': 'An unexpected error occurred'
    }), 500


if __name__ == '__main__':
    logger.info("=" * 50)
    logger.info("NetSentinel Backend Starting")
    logger.info("=" * 50)
    logger.info(f"Model loaded: {model is not None}")
    logger.info(f"Scaler loaded: {scaler is not None}")
    logger.info("Server running on http://localhost:5000")
    logger.info("=" * 50)
    
    # Run Flask development server
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True,
        use_reloader=True
    )
