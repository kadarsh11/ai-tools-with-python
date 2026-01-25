from flask import Flask, request, jsonify
from youtube_service import get_youtube_info
import os

app = Flask(__name__)

API_SECRET_KEY = os.environ.get("API_SECRET_KEY", "default-secret-key")

@app.route('/get_video_info', methods=['POST'])
def get_video_info():
    auth_header = request.headers.get('x-api-key')
    if auth_header != API_SECRET_KEY:
        return jsonify({"error": "Unauthorized"}), 401

    try:
        data = request.get_json()
        if not data or 'url' not in data:
            return jsonify({"error": "Missing 'url' in request body"}), 200

        video_url = data['url']
        with_proxy = data.get('withProxy', False)  # Default to False
        result = get_youtube_info(video_url, with_proxy=with_proxy)
        
        return jsonify(result), 200
    except Exception as e:
        # Global error handler to ensure we return 200 even on unexpected crashes
        return jsonify({"error": f"Unexpected server error: {str(e)}"}), 200

@app.errorhandler(404)
def page_not_found(e):
    return jsonify({"error": "Invalid route"}), 404

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 8000))
    app.run(debug=True, port=port, host='0.0.0.0')
