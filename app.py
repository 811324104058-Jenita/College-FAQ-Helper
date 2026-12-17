from flask import Flask,request
app=Flask(__name__)
@app.route("/")
def home():
    return "<h1>College FAQ Helper</h1><p>It works.</p>"
@app.route("/about")
def about():
    return "<h1>College FAQ Helper</h1><p>built by Jenica.</p>"
if __name__=="__main__":
    app.run(debug=True)