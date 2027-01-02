from flask import Flask
from flask_cors import CORS
from flask_session import Session

# __name__ is the name of the current Python module.
# The myapp needs to know where it’s located to set up some paths,
# and __name__ is a convenient way to tell it that.


# instance_relative_config=True tells the myapp that configuration files
# are relative to the instance folder. The instance folder is located
# outside the flaskr package and can hold local data that shouldn’t
# be committed to version control, such as configuration secrets and
# the database file.
def create_app():
    # create and configure the myapp
    myapp = Flask(__name__, instance_relative_config=True)
    myapp.config.from_object(__name__)
    myapp.config.update(SECRET_KEY='dev')
    myapp.config.from_mapping(
        SECRET_KEY="dev",
        SESSION_COOKIE_SAMESITE="None",
        SESSION_COOKIE_SECURE="Lax",
        SESSION_TYPE="filesystem",
    )
    print("~*" * 3, myapp.config, "~*" * 3)
    Session(myapp)
    CORS(myapp)
    return myapp
    
app = create_app()
