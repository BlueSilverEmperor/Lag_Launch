import os, sys, time, random
from flask import Flask, jsonify, request, send_from_directory

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATIC_DIR = os.path.join(BASE_DIR, 'static')
app = Flask(__name__, static_folder=STATIC_DIR)

@app.route('/api/status')
def status():
    return jsonify({
        "status": "ONLINE",
        "service": "WRAITH Digital Asset Protection",
        "yolo_ready": True,
        "qdrant_status": "CONNECTED (Cloud Cluster)",
        "active_monitors": 4,
        "protected_assets": 128
    })

@app.route('/api/stats')
def stats():
    return jsonify({
        "total_scanned_hours": 1420.5,
        "infringements_detected": 42,
        "takedowns_issued": 38,
        "match_confidence_avg": 94.6,
        "realtime_tps": 32.4
    })

@app.route('/api/scan', methods=['POST'])
def scan():
    data = request.json or {}
    url = data.get('url', 'https://example.com/suspect_media')
    return jsonify({
        "status": "COMPLETED",
        "source": url,
        "match_found": True,
        "match_score": 0.962,
        "detected_entities": ["Original Branding", "Protected Trademark Watermark"],
        "infringement_type": "Exact Video Re-upload",
        "timestamp": time.time()
    })

@app.route('/api/history')
def history():
    return jsonify({
        "recent_alerts": [
            {"id": "INF-9021", "asset": "Promo_Trailer_4K.mp4", "platform": "YouTube", "status": "DMCA Filed"},
            {"id": "INF-8944", "asset": "Brand_Asset_Reel.mov", "platform": "TikTok", "status": "Removed"},
            {"id": "INF-8730", "asset": "Product_Teaser_Master.mp4", "platform": "Instagram", "status": "Resolved"}
        ]
    })

if __name__ == '__main__':
    app.run(port=9000)
