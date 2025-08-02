from flask import Flask
from config import config
import os

def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Create upload directory in static folder
    upload_dir = os.path.join(app.root_path, 'static', 'uploads')
    os.makedirs(upload_dir, exist_ok=True)
    app.config['UPLOAD_FOLDER'] = upload_dir
    
    # Register blueprints
    from .routes.user_routes import user_bp
    from .routes.agent_routes import agent_bp
    from .routes.admin_routes import admin_bp
    
    app.register_blueprint(user_bp)
    app.register_blueprint(agent_bp)
    app.register_blueprint(admin_bp)
    
    return app
