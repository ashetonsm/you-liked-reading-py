import os

from flask import Flask
from flask_cors import CORS
from flask_session import Session

def create_app(test_config=None):
    # create and configure the app
    app = Flask(__name__, instance_relative_config=True)
    app.secret_key = 'dev'
    app.config.from_mapping(
        SECRET_KEY='dev',
        SESSION_TYPE='filesystem'
    )
    app.config.from_object(__name__)
    Session(app)
    CORS(app)
    # Source - https://stackoverflow.com/a/66030028
    # Posted by Jeremie Houet
    # Retrieved 2026-12-27, License - CC BY-SA 4.0

    app.config.update(SESSION_COOKIE_SAMESITE="None", SESSION_COOKIE_SECURE='Lax')

    if test_config is None:
        # load the instance config, if it exists, when not testing
        app.config.from_pyfile('config.py', silent=True)
    else:
        # load the test config if passed in
        app.config.from_mapping(test_config)

    # ensure the instance folder exists
    os.makedirs(app.instance_path, exist_ok=True)

    from . import app as home
    app.register_blueprint(home.bp)

    return app