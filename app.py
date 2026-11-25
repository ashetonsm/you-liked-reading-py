from flask import Flask
from youtubeTest import main

app = Flask(__name__)

@app.route("/")
def hello_world():
    main()
    return "<p>Hello, World!</p>"

if __name__ == "__main__":
    app.run(ssl_context=('cert.pem', 'key.pem'))