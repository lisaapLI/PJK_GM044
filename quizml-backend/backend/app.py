import os
from flask import Flask
from flask_cors import CORS
from config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Izinkan Vercel + localhost
    allowed_origins = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ]

    # Tambah domain Vercel dari environment variable
    vercel_url = os.getenv('FRONTEND_URL')
    if vercel_url:
        allowed_origins.append(vercel_url)

    CORS(app, origins=allowed_origins, supports_credentials=True)

    from routes.quiz_routes    import quiz_bp
    from routes.submit_routes  import submit_bp
    from routes.student_routes import student_bp
    from routes.auth_routes    import auth_bp

    app.register_blueprint(quiz_bp,     url_prefix='/api/quiz')
    app.register_blueprint(submit_bp,   url_prefix='/api/quiz')
    app.register_blueprint(student_bp,  url_prefix='/api/students')
    app.register_blueprint(auth_bp,     url_prefix='/api/auth')

    @app.route('/api/health')
    def health():
        return {'status': 'ok', 'message': 'QuizML API is running'}, 200

    return app

if __name__ == '__main__':
    app = create_app()
    port = int(os.getenv('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
