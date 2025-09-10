from flask import Flask, request, render_template, jsonify
from datetime import datetime
import pymongo
import os
from dotenv import load_dotenv  # ✅ Correct import

# Load environment variables
load_dotenv()

MONGO_URL = os.getenv('MONGO_URL')

# Create a new client and connect to the server
client = pymongo.MongoClient(MONGO_URL)
db = client.test
collection = db['flask_tutorial']

# Send a ping to confirm a successful connection
try:
    client.admin.command('ping')
    print("✅ Pinged your deployment. Successfully connected to MongoDB!")
except Exception as e:
    print("❌ MongoDB connection failed:", e)

app = Flask(__name__)


@app.route("/")
def home():
    data_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    return render_template('index.html', data_time=data_time)


@app.route("/about")
def about():
    return "This is about page"


@app.route("/contact")
def contact():
    return "This is contact page"


@app.route("/api/<username>")
def api_username(username):  # ✅ Renamed function
    return "User name is " + username


@app.route("/api/")
def api_data():
    name = request.values.get("name")
    age = request.values.get("age")

    res = {
        'name': name,
        'age': age
    }
    return jsonify(res)  # ✅ Use jsonify for safe JSON response


@app.route('/submit_signup', methods=['POST'])
def submit():
    form_data = dict(request.form)
    collection.insert_one(form_data)
    print("Form Data:", form_data)

    name = request.form.get('name')
    print("Name received:", name)

    return "Hello, " + str(name)


if __name__ == "__main__":
    app.run(debug=True)  # ✅ Keep only for development
