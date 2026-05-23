from flask import Flask, request

app = Flask(__name__)

# Home Page
@app.route("/")
def home():
    # Its means return ma multiple string return.
    return """ 
    <h1>Student Form</h1>
        <!--It below line is means to say that when form submit data send to route /submit. And get mean send the data to the URL. -->
    <form action="/submit" method="GET">

        <label>Name:</label>
        <input type="text" name="name">

        <br><br>

        <label>Age:</label>
        <input type="text" name="age">

        <br><br>

        <button type="submit">Send Data</button>

    </form>
    """

# Submit Route
@app.route("/submit")
def submit():

    name = request.args.get("name")
    age = request.args.get("age")

    return f"Student Name is {name} and age is {age}"


if __name__ == "__main__":
    app.run(debug=True)