"""
Local development server
For production, use WSGI server on PythonAnywhere
"""
from app import create_app

if __name__ == '__main__':
    app = create_app()
    app.run(host='127.0.0.1', port=5000, debug=app.config['DEBUG'])