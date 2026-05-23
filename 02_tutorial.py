from flask import Flask, request, redirect, url_for, session, Response

app = Flask(__name__)
app.secret_key= "mysecretkey"# it use for securly work with sessoin, its like the password, means lock the session 

@app.route("/", methods = ["GET", "POST"])
def log_in():
    if request.method == "POST":
        user_name = request.form.get("user_name")
        user_pin = request.form.get("user_pin")
        
        if user_name == "admin" and user_pin == "1423":
            session["user_name"] = user_name # store in seccion
            return redirect(url_for("home"))
        else:
            return Response("Invalide creditals. Try again", mimetype= "text/plain") # mintype mean tell to the browser what kind of contect you return and it by default HTML return,
        
    return """
    <h2>Login Page</h2>
    <form action="/" method="POST">

    <label>Enter user name</label>
    <input type="text" name="user_name" placeholder="user_name"><br>

    <label>Enter user Pin</label>
    <input type="password" name="user_pin" placeholder="user_pin"><br>

    <input type="submit" value="Login" />

</form>
    """
@app.route("/home") # After login
def home():
    if "user_name" in session:
        return f''' 
        <h2>
            Welcome {session["user_name"]}!
        </h2>
        <a href="{url_for('logout')}">Logout</a>
        '''
    return redirect(url_for("log_in"))
@app.route("/logout")
def logout():
    session.pop("user_name", None)
    return redirect(url_for("log_in"))


if __name__ == "__main__":
    app.run(debug=True)