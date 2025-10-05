from flask import Flask, request, render_template_string

app = Flask(__name__)

FORM = """
<!doctype html>
<title>Greet</title>
<h1>Enter your name</h1>
<form method=post>
  <input name=name>
  <input type=submit value=Greet>
</form>
{% if name %}
  <h2>Hello {{ name }} 👋</h2>
{% endif %}
"""

@app.route("/greet", methods=["GET","POST"])
def greet():
    name = None
    if request.method == "POST":
        name = request.form.get("name", "").strip()
    return render_template_string(FORM, name=name)

if __name__ == "__main__":
    app.run(debug=True, port=5002)
from flask import Flask, request, render_template_string

app = Flask(__name__)

FORM = """
<!doctype html>
<title>Greet</title>
<h1>Enter your name</h1>
<form method=post>
  <input name=name>
  <input type=submit value=Greet>
</form>
{% if name %}
  <h2>Hello {{ name }} 👋</h2>
{% endif %}
"""

@app.route("/greet", methods=["GET","POST"])
def greet():
    name = None
    if request.method == "POST":
        name = request.form.get("name", "").strip()
    return render_template_string(FORM, name=name)

if __name__ == "__main__":
    app.run(debug=True, port=5002)
