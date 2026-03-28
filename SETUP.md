# NetSentinel - Complete AI-Powered Anomaly Detection System

A professional cybersecurity dashboard with a machine learning backend for real-time network anomaly detection using the NSL-KDD dataset.

## 🚀 Quick Start

### Prerequisites
- Python 3.8+ installed
- pip (Python package manager)
- Modern web browser (Chrome, Firefox, Edge, Safari)

### 1. Install Dependencies
```powershell
cd "C:\Users\hp\Desktop\DMA PROJECT"
pip install -r requirements.txt
```

### 2. Start the System

**Option A: Run Everything at Once (Easiest)**
```powershell
# Batch file (Windows)
start-all.bat

# Or PowerShell
powershell -ExecutionPolicy Bypass -File .\start-all.ps1
```

**Option B: Run Services Separately**

Terminal 1 - Backend (Python API):
```powershell
python app.py
```

Terminal 2 - Frontend (Web Server):
```powershell
npm run dev
# OR
python -m http.server 8080
```

### 3. Access Dashboard
Open in browser: **http://localhost:8080/dashboard.html**

---

## 📊 System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                   Frontend Dashboard                         │
│          (HTML / Tailwind CSS / Vanilla JavaScript)          │
│        http://localhost:8080/dashboard.html                 │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │ HTTP Requests
                     │ (Port 8080 ↔ 5000)
                     ↓
┌─────────────────────────────────────────────────────────────┐
│              Backend Flask API                               │
│       (Python / Flask / scikit-learn / joblib)              │
│         http://localhost:5000/api/predict                   │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │ Feature Engineering
                     │ & Scaling
                     ↓
┌─────────────────────────────────────────────────────────────┐
│           Trained ML Model                                   │
│         (NSL-KDD Dataset)                                   │
│                                                              │
│  model.pkl (trained classifier)                            │
│  scaler.pkl (feature scaler)                               │
└─────────────────────────────────────────────────────────────┘
```

---

## 🎯 Using the Dashboard

### Input Traffic Parameters
1. **Duration (ms)**: Connection duration in milliseconds
2. **Protocol Type**: TCP, UDP, or ICMP
3. **Service**: HTTP, SMTP, FTP, SSH, or other
4. **Source Bytes**: Data sent from source
5. **Destination Bytes**: Data received at destination

### Process
1. Fill in network traffic parameters
2. Click **"DETECT ANOMALY"** button
3. Backend processes the request (~50-100ms)
4. Results display with:
   - Prediction (Normal Traffic / Attack Detected)
   - Confidence score (0-100%)
   - Response latency
   - Threat level indicator

### Generate Report
- Click **"Generate Report"** button
- Downloads analysis as text file with:
  - Prediction results
  - Confidence metrics
  - Input parameters
  - Recommendations

---

## 🔌 API Endpoints

### Health Check
```
GET http://localhost:5000/api/health

✓ Response: 200 OK
{
  "status": "healthy",
  "model_loaded": true,
  "scaler_loaded": true
}
```

### Make Prediction
```
POST http://localhost:5000/api/predict

Content-Type: application/json

Body:
{
  "duration": 240,
  "protocol_type": "TCP",
  "service": "HTTP",
  "src_bytes": 4520,
  "dst_bytes": 1024
}

✓ Response: 200 OK
{
  "prediction": "Normal Traffic",      // or "Attack Detected"
  "prediction_code": 0,                 // 0=Normal, 1=Attack
  "confidence": 0.9245,                 // 0.0-1.0
  "probability": {
    "normal": 0.9245,
    "attack": 0.0755
  },
  "threat_level": "Low",                // Low/High
  "timestamp": "2026-03-21T16:22:05"
}
```

### Model Information
```
GET http://localhost:5000/api/model-info

✓ Response: 200 OK
{
  "model_name": "NSL-KDD Anomaly Detection Model",
  "version": "1.0",
  "features": 42,
  "classes": {
    "0": "Normal Traffic",
    "1": "Attack Detected"
  }
}
```

### API Documentation
```
GET http://localhost:5000

✓ Response: API documentation with all endpoints
```

---

## 📁 Project Structure

```
DMA PROJECT/
├── dashboard.html              # Frontend UI (Tailwind CSS)
├── script.js                   # Frontend JavaScript (API calls)
├── styles.css                  # Archived (using Tailwind)
├── app.py                      # Backend Flask API ⭐
├── requirements.txt            # Python dependencies
├── model.pkl                   # Trained ML model
├── scaler.pkl                  # Feature scaler
├── start-all.bat              # Windows startup script
├── start-all.ps1              # PowerShell startup script
├── run-server.bat             # Manual server starter
├── BACKEND_SETUP.md           # Backend documentation
├── SETUP.md                   # This file
├── README.md                  # Project overview
└── archive/                   # NSL-KDD dataset files
```

---

## 🛠️ Backend Architecture

### Flask Application Structure
```
app.py
├── Model Loading
│   ├── Load model.pkl (joblib)
│   └── Load scaler.pkl (joblib)
├── Feature Engineering
│   ├── Encode protocol_type (TCP=0, UDP=1, ICMP=2)
│   ├── Encode service (HTTP=0, SMTP=1, FTP=2, etc.)
│   └── Fill missing features with defaults
├── Scaling
│   └── Apply pre-trained scaler
├── API Endpoints
│   ├── GET /api/health
│   ├── GET /api/model-info
│   ├── POST /api/predict
│   └── GET / (documentation)
└── Error Handling
    └── Graceful error responses
```

### NSL-KDD Dataset
- **41 Features** capturing network connection characteristics
- **Binary Classification**: Normal Traffic (0) vs Attack (1)
- **Classes**:
  - Normal: Legitimate network traffic
  - Attack: DoS, Probe, R2L, U2R attacks

### Feature Set (42 total)
1. Duration, Protocol Type, Service (inputs)
2. Packet Size (src_bytes, dst_bytes)
3. Connection Flags (SYN, FIN, RST, etc.)
4. Connection Stats (count, srv_count, login attempts)
5. Error Rates (serror_rate, rerror_rate)
6. Host-based Features (dst_host_count, etc.)

---

## 🔒 Security & Error Handling

### Input Validation
- Checks required fields present
- Validates data types (numbers, strings)
- Handles missing values gracefully

### Error Responses
```json
// Invalid input
{
  "error": "Validation error",
  "message": "Protocol type required"
}

// Model not loaded
{
  "error": "Model not loaded",
  "message": "Ensure model.pkl exists"
}

// Server error
{
  "error": "Internal server error",
  "message": "An unexpected error occurred"
}
```

### CORS (Cross-Origin Resource Sharing)
- Flask-CORS enabled for frontend access
- Allows requests from http://localhost:8080
- Configurable for production deployment

---

## 🚨 Troubleshooting

### Backend Won't Start
```powershell
# Check Python installation
python --version

# Check dependencies
pip list | findstr Flask

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Port Already in Use
```powershell
# Find process using port 5000
netstat -ano | findstr :5000

# Kill process (replace PID)
taskkill /PID <PID> /F
```

### Model Loading Error
```
[x] Ensure model.pkl in project directory
[x] Ensure scaler.pkl in project directory
[x] Check file permissions
[x] Verify joblib installed: pip install joblib
```

### CORS/Connection Errors
- Clear browser cache (Ctrl+Shift+Del)
- Try incognito/private window
- Ensure both ports 5000 and 8080 accessible
- Check Windows Firewall settings

---

## 📊 Example Predictions

### Normal Traffic
```json
Input: {
  "duration": 240,
  "protocol_type": "TCP",
  "service": "HTTP",
  "src_bytes": 4520,
  "dst_bytes": 1024
}

Output:
{
  "prediction": "Normal Traffic",
  "confidence": 0.92,
  "threat_level": "Low"
}
```

### Attack Detected
```json
Input: {
  "duration": 5000,
  "protocol_type": "ICMP",
  "service": "other",
  "src_bytes": 0,
  "dst_bytes": 0
}

Output:
{
  "prediction": "Attack Detected",
  "confidence": 0.87,
  "threat_level": "High"
}
```

---

## 🔧 Development & Customization

### Modify Model
1. Retrain with new data
2. Export as model.pkl using joblib
3. Update scaler.pkl if preprocessing changes
4. Restart backend

### Add Features
```python
# In app.py, add to FEATURE_NAMES and feature engineering logic
FEATURE_NAMES = [..., 'new_feature', ...]

def prepare_features(...):
    features['new_feature'] = calculate_feature(...)
```

### Change Ports
```powershell
# Backend port
python app.py --port 5000

# Frontend port
python -m http.server 9000
```

---

## 📈 Performance

| Metric | Value |
|--------|-------|
| Backend Response Time | 50-100ms |
| Memory Usage | ~500MB |
| Model Size | ~2-5MB (depends on algorithm) |
| Max Connections | Depends on deployment |
| Latency (P95) | <200ms |

---

## 🚀 Production Deployment

### Using Gunicorn (Production Server)
```powershell
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Using Docker
```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

### Deploy to Cloud
- AWS EC2 / ECS
- Google Cloud Run
- Microsoft Azure App Service
- Heroku (free tier available)

---

## 📚 Resources

### Documentation
- [Flask Documentation](https://flask.palletsprojects.com/)
- [scikit-learn Guide](https://scikit-learn.org/)
- [joblib Usage](https://joblib.readthedocs.io/)
- [NSL-KDD Dataset](https://www.unb.ca/cic/datasets/nsl.html)

### Related Technologies
- [Tailwind CSS](https://tailwindcss.com/)
- [Material Design Icons](https://fonts.google.com/icons)
- [Python Best Practices](https://pep8.org/)

---

## 📝 License

This project is provided for educational and commercial development purposes.

---

## 🎯 Next Steps

1. **Test the System**
   - Use sample inputs in dashboard
   - Try different attack patterns
   - Monitor backend logs

2. **Improve Accuracy**
   - Collect more training data
   - Tune model hyperparameters
   - Implement cross-validation

3. **Add Features**
   - Real-time alerts
   - Database logging
   - Advanced visualization
   - API authentication

4. **Deploy**
   - Choose hosting platform
   - Configure HTTPS/SSL
   - Set up monitoring
   - Scale horizontally

---

## 💡 Support

For issues or questions:
1. Check BACKEND_SETUP.md
2. Review app.py comments
3. Check browser console (F12)
4. Check backend terminal output
5. Verify all files exist in project directory

---

**NetSentinel v4.2 - Neural Engine Real-time Analysis**  
*The Sovereign Observer | Command Your Network Intelligence*

Build: March 21, 2026  
Status: ✅ Complete & Ready to Deploy
