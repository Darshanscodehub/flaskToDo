from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

TEMPLATE = """
<!doctype html>
<title>Todo</title>
<h1>Simple Todo</h1>
<form method="post">
  <input name="task" placeholder="New task">
  <button>Add</button>
</form>
<ul>
  {% for t in tasks %}
    <li>{{t}}</li>
  {% endfor %}
</ul>
"""

tasks = []

@app.route("/", methods=["GET","POST"])
def index():
    if request.method == "POST":
        task = request.form.get("task")
        if task:
            tasks.append(task)
        return redirect("/")
    return render_template_string(TEMPLATE, tasks=tasks)

if __name__ == "__main__":
    # host=0.0.0.0 so VM/host can access if needed; in Windows local test, localhost also works
    app.run(host="0.0.0.0", port=5000, debug=True)
