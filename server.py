from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def hello_world():
    return "<p>Hello, World CH59</p>"

@app.route("/cohort59")
def hi():
    return "<h1>Hello Cohort#59</h1>"

@app.get("/home")
def home():
    print("Home endpoint accessed")
    return "Welcome to the homepage!"

students = [
    {"id": 1, "name": "Bruce", "age": 54, "email": "batman@gmail.com"},
    {"id": 2, "name": "Pam", "age": 29, "email": "batgirl@gmail.com"}]

@app.get("/api/students")
def student():
    print("Students endpoint accessed")
    student_names = ["Britney","James","Alexander","Ray","David","Maryna"]
    #return student_names
    return students

@app.post("/api/students")
def add_student():
    data = request.json
    # students
    return { "new_student": data}

@app.get("/greet/<name>")
def greet(name):
    return f"Hello {name}"

@app.get("/contact")
def contact_api():
    print("Contact API endpoint accessed")
    user = {"name": "Peter", "age":35}
    return user

#http://127.0.0.1:5000/about
@app.get("/about")
def about_me():
    print("About endpoint accessed")
    return "<h1> This is the about me page </>"

products = ["laptop","mouse","keyboard"]

@app.get("/api/product")
def get_product_list():
    return {"count": len(products)}


app.run(debug=True, port = 5000)