from flask import Flask, redirect, url_for, render_template, request, session

app = Flask(__name__)
app.secret_key = "concac"

@app.route("/")
@app.route("/home")
def home():
    return render_template("index.html")
@app.route("/upload-image")
def upload_Image():
    pass





if __name__ == "__main__":
    app.run(debug=True)
