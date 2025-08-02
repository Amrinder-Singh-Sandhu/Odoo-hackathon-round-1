# Debug script to check session and admin access
from flask import Flask, session, jsonify
import sys
import os

# Add the project root to Python path
sys.path.insert(0, os.path.abspath('.'))

from app import create_app

app = create_app('development')

@app.route('/debug/session')
def debug_session():
    """Debug endpoint to check current session state"""
    return jsonify({
        'session_data': dict(session),
        'user_id': session.get('user_id'),
        'username': session.get('username'), 
        'role': session.get('role'),
        'session_keys': list(session.keys())
    })

@app.route('/debug/clear-session')
def clear_session():
    """Clear the session for testing"""
    session.clear()
    return jsonify({'message': 'Session cleared'})

if __name__ == '__main__':
    print("🔍 Debug server starting...")
    print("📍 Visit http://localhost:5001/debug/session to check session")
    print("🧹 Visit http://localhost:5001/debug/clear-session to clear session")
    app.run(debug=True, port=5001)
