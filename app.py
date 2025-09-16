from flask import Flask, render_template, url_for

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/profile')
def profile():
    return render_template('profile.html')

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    # host="0.0.0.0" makes it accessible on the same WiFi network
    app.run(host="0.0.0.0", port=5000, debug=True)