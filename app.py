from flask import Flask, render_template_string, request

app = Flask(__name__)

SKILLS = ["Python", "SQL", "Power BI", "Excel", "Java", "HTML", "CSS", "Pandas"]

HTML = """
<h2>Resume Analyzer</h2>
<form method="POST" enctype="multipart/form-data">
<input type="file" name="resume" required>
<button type="submit">Analyze</button>
</form>
{% if result %}
<h3>Score: {{ result.score }} / 100</h3>
<p><b>Found:</b> {{ result.found }}</p>
<p><b>Missing:</b> {{ result.missing }}</p>
{% endif %}
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        file = request.files["resume"]
        text = file.read().decode("utf-8", errors="ignore")
        found = [s for s in SKILLS if s.lower() in text.lower()]
        missing = [s for s in SKILLS if s.lower() not in text.lower()]
        score = int(len(found) / len(SKILLS) * 100)
        result = {"score": score, "found": ", ".join(found), "missing": ", ".join(missing)}
    return render_template_string(HTML, result=result)

if __name__ == "__main__":
    app.run(debug=True)
