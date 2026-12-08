from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return 'Hello from Flask'

@app.route('/about')
def about():
    return "Alex stinks"

@app.route('/topic/<topic_name>')
def topic(topic_name):
    return 'Topic:' + topic_name

@app.route('/help')
def help():
    return 'Get a Job Broke *** ******* *****'

@app.route('/language/<language_name>')
def language(language_name):
    return 'Language:' + language_name


if __name__ == '__main__':
    app.run(debug=True)

