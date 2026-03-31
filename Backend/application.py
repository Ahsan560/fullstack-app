from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv  # Add this
from datetime import datetime

load_dotenv()  # Add this line

application = Flask(__name__)
CORS(application)

# In-memory storage (replace with database for production)
storage = []

# For production, use environment variables
DATABASE_URL = os.environ.get('DATABASE_URL', None)

if DATABASE_URL:
    # PostgreSQL setup
    import psycopg2
    from psycopg2.extras import RealDictCursor
    
    def get_db_connection():
        conn = psycopg2.connect(DATABASE_URL)
        return conn
    
    def init_db():
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('''
            CREATE TABLE IF NOT EXISTS texts (
                id SERIAL PRIMARY KEY,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()
        cur.close()
        conn.close()
    
    init_db()
else:
    # Use in-memory storage for development
    print("Running with in-memory storage (no database configured)")

@application.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy'}), 200

@application.route('/api/texts', methods=['POST'])
def create_text():
    data = request.get_json()
    
    if not data or 'content' not in data:
        return jsonify({'error': 'Content is required'}), 400
    
    content = data['content']
    
    if DATABASE_URL:
        try:
            conn = get_db_connection()
            cur = conn.cursor(cursor_factory=RealDictCursor)
            cur.execute(
                'INSERT INTO texts (content) VALUES (%s) RETURNING id, content, created_at',
                (content,)
            )
            new_text = cur.fetchone()
            conn.commit()
            cur.close()
            conn.close()
            return jsonify(dict(new_text)), 201
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    else:
        # In-memory storage
        new_text = {
            'id': len(storage) + 1,
            'content': content,
            'created_at': datetime.now().isoformat()
        }
        storage.append(new_text)
        return jsonify(new_text), 201

@application.route('/api/texts', methods=['GET'])
def get_texts():
    if DATABASE_URL:
        try:
            conn = get_db_connection()
            cur = conn.cursor(cursor_factory=RealDictCursor)
            cur.execute('SELECT id, content, created_at FROM texts ORDER BY created_at DESC')
            texts = cur.fetchall()
            cur.close()
            conn.close()
            return jsonify([dict(text) for text in texts]), 200
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    else:
        # In-memory storage
        return jsonify(storage[::-1]), 200

@application.route('/', methods=['GET'])
def index():
    return jsonify({
        'message': 'Text Storage API',
        'endpoints': {
            'POST /api/texts': 'Create a new text entry',
            'GET /api/texts': 'Retrieve all text entries'
        }
    }), 200

if __name__ == '__main__':
    application.run(debug=True, host='0.0.0.0', port=5000)