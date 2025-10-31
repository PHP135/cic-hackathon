from flask import Flask, redirect, url_for, render_template, request, session

app = Flask(__name__)
app.secret_key = "concac"

@app.route("/")
@app.route("/home")
def home():
    return render_template("index.html")
@app.route('/disease-display')
def disease_Display():
    return render_template("monitor.html")
@app.route('/weather-condition')
def weather():
    return render_template("weather.html")




if __name__ == "__main__":
    app.run(debug=True)