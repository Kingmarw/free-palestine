from flask import Flask, render_template,redirect,request
import sqlite3
app = Flask(__name__)

@app.route("/")
def home():
    db = sqlite3.connect("app.db")
    cr = db.cursor()
    cr.execute("select * from users")
    dataFetch = cr.fetchall()
    print(dataFetch)
    return render_template("index.html",title="home", data=dataFetch)

@app.route("/login", methods=['POST'])
def login():
    db = sqlite3.connect("app.db")
    cr = db.cursor()
    cr.execute("CREATE TABLE if not exists users(user_id INTEGER PRIMARY KEY AUTOINCREMENT, name text, msg text)")
    name = request.form.get("name")
    msg = request.form.get("msg")
    print(name)
    print(msg)
    cr.execute("INSERT INTO users(name,msg) VALUES(?,?)",(name, msg))
    db.commit()
    db.close()
    return redirect("/")


@app.route("/about")
def about():
    return render_template("about.html", title="about")

@app.route("/kod")
def n():
    return render_template("asd.html", title="asd")

if __name__ == "__main__":
    app.run(debug=True, port=9000)