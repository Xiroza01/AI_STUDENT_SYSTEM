import os
from flask import Flask, render_template

def create_app(test_config=None):
    # create and configure the app
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY='dev',
        DATABASE=os.path.join(app.instance_path, 'ai_student.sqlite'),
        MAX_CONTENT_LENGTH=16 * 1024 * 1024, # 16 MB max upload size
        UPLOAD_FOLDER=os.path.join(app.root_path, 'static', 'uploads')
    )git add .
    if test_config is None:
        # load the instance config, if it exists, when not testing
        app.config.from_pyfile('config.py', silent=True)
    else:
        # load the test config if passed in
        app.config.from_mapping(test_config)

    # ensure the instance folder exists
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass
        
    # ensure upload folder exists
    try:
        os.makedirs(app.config['UPLOAD_FOLDER'])
    except OSError:
        pass

    import database
    database.init_app(app)
    
    # Import and register blueprints
    from routes import auth, admin, student, main, reports, materials, chatbot
    app.register_blueprint(auth.bp)
    app.register_blueprint(admin.bp)
    app.register_blueprint(student.bp)
    app.register_blueprint(main.bp)
    app.register_blueprint(reports.bp)
    app.register_blueprint(materials.bp)
    app.register_blueprint(chatbot.bp)

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)
