## Backend Setup & Running Guide

### Quick Start
The NetSentinel system consists of two parts:
1. **Frontend**: HTML/JavaScript dashboard (runs on port 8080)
2. **Backend**: Python Flask ML API (runs on port 5000)

Both must be running for the dashboard to make real predictions.

---

## Installation

### 1. Install Python Dependencies

```powershell
# Navigate to project directory
cd C:\Users\hp\Desktop\DMA PROJECT

# Install required packages
pip install -r requirements.txt
```

**Requirements.txt includes:**
- Flask 2.3.3 - Web framework
- Flask-CORS 4.0.0 - Handle cross-origin requests
- joblib 1.3.1 - Load model and scaler
- numpy 1.24.3 - Numerical operations
- pandas 2.0.3 - Data manipulation
- scikit-learn 1.3.0 - ML library

---

## Running the Application

### Option 1: Two Terminal Windows (Recommended)

**Terminal 1 - Start Backend (Python)**
```powershell
cd C:\Users\hp\Desktop\DMA PROJECT
python app.py
```

You should see:
```
==================================================
NetSentinel Backend Starting
==================================================
Model loaded: True
Scaler loaded: True
Server running on http://localhost:5000
==================================================
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://0.0.0.0:5000
```

**Terminal 2 - Start Frontend (Web Server)**
```powershell
cd C:\Users\hp\Desktop\DMA PROJECT
npm run dev
```

Or manually:
```powershell
python -m http.server 8080
```

---

### Option 2: Single Terminal (Sequential)

```powershell
# Start backend
python app.py

# In new terminal, start frontend
npm run dev
```

---

## Access the Dashboard

Once both servers are running:

1. **Frontend Dashboard**: http://localhost:8080/dashboard.html
2. **Backend API**: http://localhost:5000
3. **Backend Health Check**: http://localhost:5000/api/health
4. **Model Info**: http://localhost:5000/api/model-info

---

## Using the Dashboard

### 1. Input Network Parameters
Fill in the form with network traffic data:
- **Duration (ms)**: Connection duration in milliseconds
- **Protocol Type**: TCP, UDP, or ICMP
- **Service**: HTTP, SMTP, FTP, SSH, or other
- **Source Bytes**: Bytes sent from source
- **Destination Bytes**: Bytes received at destination

### 2. Click "DETECT ANOMALY"
- The frontend sends data to backend API
- Backend loads the trained ML model
- Model processes the data and returns prediction
- Results display in real-time

### 3. View Results
The dashboard shows:
- **Prediction**: "Normal Traffic" or "Attack Detected"
- **Confidence**: Model confidence percentage (0-100%)
- **Latency**: Time taken for prediction
- **Threat Level**: Visual indicator (Low/Medium/High Risk)

### 4. Generate Report
Click "Generate Report" button to download analysis as text file

---

## API Endpoints

### 1. Health Check
```
GET http://localhost:5000/api/health

Response:
{
  "status": "healthy",
  "timestamp": "2026-03-21T16:22:05.123456",
  "model_loaded": true,
  "scaler_loaded": true
}
```

### 2. Make Prediction
```
POST http://localhost:5000/api/predict

Input:
{
  "duration": 240,
  "protocol_type": "TCP",
  "service": "HTTP",
  "src_bytes": 4520,
  "dst_bytes": 1024
}

Response:
{
  "prediction": "Normal Traffic",
  "prediction_code": 0,
  "confidence": 0.9245,
  "probability": {
    "normal": 0.9245,
    "attack": 0.0755
  },
  "timestamp": "2026-03-21T16:22:05.123456",
  "threat_level": "Low",
  "input_parameters": {...}
}
```

### 3. Model Information
```
GET http://localhost:5000/api/model-info

Response:
{
  "model_name": "NSL-KDD Anomaly Detection Model",
  "version": "1.0",
  "dataset": "NSL-KDD",
  "features": 42,
  "feature_names": [...],
  "classes": {
    "0": "Normal Traffic",
    "1": "Attack Detected"
  }
}
```

---

## Backend Architecture

### Feature Engineering
The backend automatically:
1. **Encodes categorical variables**:
   - Protocol Type: TCP=0, UDP=1, ICMP=2
   - Service: HTTP=0, SMTP=1, FTP=2, SSH=3, etc.
   - Flag: Various connection states

2. **Fills missing features** with sensible defaults:
   - Connection stats (count, srv_count) = average values
   - Error rates = 0.0 (normal)
   - Flags = SF (normal data transfer)

3. **Applies scaling**:
   - Uses the pre-trained scaler.pkl
   - Ensures features are normalized to model's training scale

4. **Makes prediction**:
   - Feeds scaled features to model.pkl
   - Returns probability and classification

### Model Details
- **Dataset**: NSL-KDD (Network Security Lab KDD)
- **Task**: Binary classification
  - Class 0: Normal Traffic
  - Class 1: Attack Detected
- **Features**: 42 network traffic characteristics
- **Input size**: [1, 42] (batch_size=1, features=42)

---

## Troubleshooting

### Issue: "Backend error: Connection refused"
**Solution**: 
- Make sure Python backend is running with `python app.py`
- Check that it says "Running on http://0.0.0.0:5000"
- Verify no other process is using port 5000

### Issue: "Model not loaded"
**Solution**:
- Ensure `model.pkl` and `scaler.pkl` exist in project directory
- Check file permissions
- Verify joblib is installed: `pip install joblib`

### Issue: "Invalid request - JSON parsing error"
**Solution**:
- Check that all required fields are provided
- Verify data types match (duration, src_bytes, dst_bytes = numbers)
- Protocol_type and service must be strings

### Issue: CORS errors in browser console
**Solution**:
- Flask-CORS is already configured in app.py
- If issues persist, clear browser cache
- Try accessing from http://localhost:8080 only

### Issue: Port 5000 already in use
**Solution**:
```powershell
# Find process using port 5000
netstat -ano | findstr :5000

# Kill the process (replace PID with actual process ID)
taskkill /PID <PID> /F
```

---

## Development Tips

### Testing the API with curl
```powershell
# Test health endpoint
curl http://localhost:5000/api/health

# Test prediction
$data = @{
    duration = 240
    protocol_type = "TCP"
    service = "HTTP"
    src_bytes = 4520
    dst_bytes = 1024
} | ConvertTo-Json

curl -X POST http://localhost:5000/api/predict `
  -H "Content-Type: application/json" `
  -d $data
```

### Testing with Python requests
```python
import requests
import json

url = "http://localhost:5000/api/predict"
data = {
    "duration": 240,
    "protocol_type": "TCP",
    "service": "HTTP",
    "src_bytes": 4520,
    "dst_bytes": 1024
}

response = requests.post(url, json=data)
print(json.dumps(response.json(), indent=2))
```

### Viewing Backend Logs
- All predictions are logged to console
- Format: `Prediction: <result> | Confidence: <value> | Parameters...`
- Useful for debugging and monitoring

---

## Performance Notes

- **Prediction Time**: ~50-100ms (depends on system)
- **Memory Usage**: ~500MB (model loading)
- **Concurrent Requests**: Flask dev server supports basic concurrency
- **Production Use**: For production, use wsgiref or gunicorn

---

## Next Steps

1. **Improve Model**:
   - Train with more recent data
   - Tune hyperparameters
   - Test on real network traffic

2. **Enhance Backend**:
   - Add database logging
   - Implement caching
   - Add authentication

3. **Improve Frontend**:
   - Add real-time charts
   - Implement alert system
   - Add threat intelligence integration

4. **Deploy**:
   - Use gunicorn for production Flask
   - Deploy to AWS/Azure/GCP
   - Add SSL/TLS security

---

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the code comments in app.py
3. Check Flask documentation: https://flask.palletsprojects.com/
4. Check scikit-learn docs: https://scikit-learn.org/

---

**NetSentinel v4.2** - Neural Engine Real-time Analysis  
Build Date: March 21, 2026
