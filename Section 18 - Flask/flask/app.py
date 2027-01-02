from flask import Flask
'''
It creates a Flask application instance. The __name__ variable is passed to the Flask constructor to determine the root path of the application. This is important for locating resources and templates within the application.
The Flask instance is the central object that holds the configuration, routes, and other components of the application. It is used to define routes, handle requests, and manage the overall behavior of the web application.
'''
## WSGI Application
app = Flask(__name__)

@app.route("/")
def welcome():
    return "Welcome to this Flask application! This should be amazing!"

@app.route("/index")
def index():
    return "This is the index page!"

if __name__ == "__main__":
    app.run(debug=True)