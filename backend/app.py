from flask import Flask, render_template_string

app = Flask(__name__)


@app.route("/")
def home():
    return render_template_string("""
        <h1>Hello from Flask!</h1>
        <p>This JPG is served by the Flask backend.</p>
        <img src="{{ url_for('static', filename='project.jpg') }}"
             alt="DevOps project image" width="480">
    """)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
