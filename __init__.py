from flask import Flask
from flask_cors import CORS
from flask_session import Session

# __name__ is the name of the current Python module.
# The app needs to know where it’s located to set up some paths,
# and __name__ is a convenient way to tell it that.


# instance_relative_config=True tells the app that configuration files
# are relative to the instance folder. The instance folder is located
# outside the flaskr package and can hold local data that shouldn’t
# be committed to version control, such as configuration secrets and
# the database file.
def create_app():
    # create and configure the app
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(__name__)
    app.config.update(SECRET_KEY='dev')
    app.config.from_mapping(
        SECRET_KEY="dev",
        SESSION_COOKIE_SAMESITE="None",
        SESSION_COOKIE_SECURE="Lax",
        SESSION_TYPE="filesystem",
    )
    print("~*" * 3, app.config, "~*" * 3)
    Session(app)
    CORS(app)
    return app
