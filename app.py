from flask import Flask, render_template_string

app = Flask(__name__)

photos = [
    {"url": "...", "caption": "..."}
]

classmates = [
    "Enya Flores",
    "Calev Mendez",
    "Sarveen Gill",
    "Sasha Ignacio"
]

attendance = {
    "Enya Flores": "Present",
    "Calev Mendez": "Absent",
    "Sarveen Gill": "Present",
    "Sasha Ignacio": "Late"
}

# CLASS PHOTOS
photos = [
    {
        "url": "https://picsum.photos/300?random=1",
        "caption": "Class Activity 1"
    },
    {
        "url": "https://picsum.photos/300?random=2",
        "caption": "Group Work"
    },
    {
        "url": "https://picsum.photos/300?random=3",
        "caption": "Presentation Day"
    }
]

style = """
<style>
    body {
        font-family: Arial;
        background-image: url('https://picsum.photos/1200/800');
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        text-align: center;
    }

    h1 {
        color: #333;
    }

    .container {
        background: rgba(255, 255, 255, 0.9);
        padding: 20px;
        margin: 40px auto;
        width: 60%;
        border-radius: 10px;
        box-shadow: 0 0 10px gray;
    }

    a {
        display: inline-block;
        margin: 10px;
        padding: 10px 20px;
        background-color: #007BFF;
        color: white;
        text-decoration: none;
        border-radius: 5px;
        cursor: pointer;
    }

    a:hover {
        background-color: #0056b3;
    }

    table {
        margin: auto;
        border-collapse: collapse;
    }

    th, td {
        padding: 10px;
        border: 1px solid #ccc;
    }

    img {
        border-radius: 10px;
    }

    ul {
        list-style: none;
        padding: 0;
    }

    li {
        padding: 5px;
    }
</style>
"""

# HOME
@app.route("/")
def home():
    return render_template_string(style + """
    <div class="container">
        <h1>Welcome to Our Class Website</h1>
        <p>This is our ICT Project</p>

        <a href="/classmates">Classmate List</a>
        <a href="/attendance">Attendance Tracker</a>
        <a href="/photos">Class Photos</a>
    </div>
    """)

# CLASSMATES
@app.route("/classmates")
def classmates_page():
    return render_template_string(style + """
    <div class="container">
        <h1>Classmate List</h1>

        <ul>
        {% for name in classmates %}
            <li>{{ name }}</li>
        {% endfor %}
        </ul>

        <a href="/">Back</a>
    </div>
    """, classmates=classmates)

# ATTENDANCE
@app.route("/attendance")
def attendance_page():
    return render_template_string(style + """
    <div class="container">
        <h1>Attendance Tracker</h1>

        <table>
            <tr>
                <th>Name</th>
                <th>Status</th>
            </tr>

            {% for name, status in attendance.items() %}
            <tr>
                <td>{{ name }}</td>
                <td>{{ status }}</td>
            </tr>
            {% endfor %}
        </table>

        <br>
        <a href="/">Back</a>
    </div>
    """, attendance=attendance)

# PHOTOS
@app.route("/photos")
def photos_page():
    return render_template_string(style + """
    <div class="container">
        <h1>Class Photos</h1>

        {% for photo in photos %}
            <div style="margin-bottom:20px;">
                <img src="{{ photo.url }}" width="300"><br>
                <p>{{ photo.caption }}</p>
            </div>
        {% endfor %}

        <a href="/">Back</a>
    </div>
    """, photos=photos)

# RUN SERVER
if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)python app.py