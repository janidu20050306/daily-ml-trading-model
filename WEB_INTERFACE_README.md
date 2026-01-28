# ML Trading System - Web Interface

Complete web interface for the ML Trading System with Flask backend and modern HTML/CSS/JS frontend.

## 🚀 Quick Start

### 1. Start the Backend API

```bash
# Windows
start_backend.bat

# Or manually:
cd backend
python app.py
```

The API will start on `http://localhost:5000`

### 2. Open the Dashboard

```bash
# Windows
start_dashboard.bat

# Or manually:
# Open frontend/index.html in your browser
```

## 📁 Structure

```
├── backend/
│   └── app.py              # Flask REST API
├── frontend/
│   ├── index.html          # Dashboard HTML
│   ├── styles.css          # Modern dark theme CSS
│   └── app.js              # Dashboard JavaScript
├── start_backend.bat       # Start Flask server
└── start_dashboard.bat     # Open dashboard
```

## 🎯 Features

### Backend API (Flask)

**Endpoints:**

- `GET /api/health` - Health check
- `GET /api/signals` - Get trading signals for all symbols
- `GET /api/stock/<symbol>` - Get detailed stock data
- `GET /api/model/performance` - Get model metrics
- `POST /api/train` - Trigger model training
- `GET /api/watchlist` - Get watchlist
- `GET /api/portfolio` - Get portfolio summary

**Example:**

```bash
curl http://localhost:5000/api/signals
curl http://localhost:5000/api/stock/AAPL
curl http://localhost:5000/api/model/performance
```

### Frontend Dashboard

**Features:**

1. **Real-Time Stats**
   - Model accuracy
   - Active signals count
   - Portfolio value
   - Sharpe ratio

2. **Trading Signals**
   - Live signal display
   - Filter by BUY/HOLD
   - Probability scores
   - Stop loss & take profit levels
   - Technical indicators (RSI, MACD)

3. **Model Performance**
   - Random Forest metrics
   - XGBoost metrics
   - Ensemble metrics
   - Accuracy, Precision, Recall, F1, AUC-ROC

4. **Watchlist**
   - Quick access to favorite stocks
   - Click to view details

5. **Interactive Features**
   - Auto-refresh every 60 seconds
   - Manual refresh button
   - Signal filtering
   - Responsive design

## 🎨 Design

- **Modern Dark Theme** with glassmorphism
- **Gradient Accents** for visual appeal
- **Smooth Animations** for better UX
- **Responsive Layout** for all screen sizes
- **Color-Coded Signals** (Green for BUY, Orange for HOLD)

## 🔧 API Integration

The frontend connects to the Flask backend at `http://localhost:5000/api`.

To change the API URL, edit `frontend/app.js`:

```javascript
const API_BASE_URL = "http://your-api-url:5000/api";
```

## 📊 Usage

### View Trading Signals

1. Start the backend
2. Open the dashboard
3. Signals load automatically
4. Filter by BUY/HOLD using the buttons
5. View probability, price levels, and indicators

### Check Model Performance

Scroll to the "Model Performance" section to see:

- Accuracy percentages
- Precision and recall
- F1 scores
- AUC-ROC values

### Refresh Data

Click the "Refresh" button in the header to manually update all data.

### Train Models

Click "Train Models" to trigger a new training run (requires confirmation).

## 🛠️ Development

### Add New Features

**Backend (app.py):**

```python
@app.route('/api/your-endpoint', methods=['GET'])
def your_function():
    return jsonify({'data': 'your data'})
```

**Frontend (app.js):**

```javascript
async function loadYourData() {
  const response = await fetch(`${API_BASE_URL}/your-endpoint`);
  const data = await response.json();
  // Update UI
}
```

### Customize Styling

Edit `frontend/styles.css` to change:

- Colors (`:root` variables)
- Layouts (grid/flexbox)
- Animations
- Responsive breakpoints

## 🔒 Security Notes

- **CORS is enabled** for development (disable in production)
- **No authentication** currently (add JWT/OAuth for production)
- **API runs on localhost** (deploy behind reverse proxy for production)

## 🚀 Production Deployment

### Backend

```bash
# Use gunicorn for production
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 backend.app:app
```

### Frontend

- Deploy static files to CDN/S3
- Or serve via Flask:

```python
@app.route('/')
def index():
    return send_from_directory('frontend', 'index.html')
```

## 📝 TODO

- [ ] Add authentication
- [ ] Implement WebSocket for real-time updates
- [ ] Add price charts (Chart.js/Plotly)
- [ ] Historical signal performance
- [ ] Portfolio management interface
- [ ] Trade execution interface
- [ ] Email/SMS alerts
- [ ] Mobile app version

## ⚠️ Disclaimer

This interface is for educational purposes only. Not financial advice.

---

**Enjoy your ML Trading System Dashboard! 🚀📈**
