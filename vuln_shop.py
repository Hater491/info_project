import sqlite3
from flask import Flask, request, session, redirect, url_for, render_template

app = Flask(__name__)
app.secret_key = 'too_easy_secret_key'

DB = "shop.db"


def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        conn = get_db()
        # УЯЗВИМОСТЬ: SQL собирается конкатенацией строк (SQL-инъекция)
        query = f"SELECT * FROM users WHERE username = '{username}'"
        user = conn.execute(query).fetchone()

        if user is not None:
            if user["password"] != password:
                conn.close()
                error = "Ошибка авторизации: неверный пароль."
                return render_template("login.html", error=error)

            session["username"] = user["username"]
            session["is_admin"] = user["is_admin"]
            conn.close()
            return redirect(url_for("admin" if user["is_admin"] else "shop"))

        conn.execute(
            f"INSERT INTO users (username, password, is_admin) VALUES ('{username}', '{password}', 0)"
        )
        conn.commit()
        conn.close()

        session["username"] = username
        session["is_admin"] = 0
        return redirect(url_for("shop"))

    return render_template("login.html", error=error)


@app.route("/shop")
def shop():
    if "username" not in session:
        return redirect(url_for("login"))
    if session.get("is_admin"):
        return redirect(url_for("admin"))

    conn = get_db()
    products = conn.execute("SELECT * FROM products").fetchall()
    conn.close()
    return render_template(
        "shop.html",
        products=products,
        username=session["username"],
        is_admin=session["is_admin"],
    )


@app.route("/admin")
def admin():
    if "username" not in session or not session.get("is_admin"):
        return redirect(url_for("login"))

    conn = get_db()
    users = conn.execute("SELECT id, username, password, is_admin FROM users").fetchall()
    conn.close()
    return render_template("admin.html", users=users, username=session["username"])


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True, port=5000)
