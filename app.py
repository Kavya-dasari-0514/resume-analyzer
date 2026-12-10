from flask import Flask, render_template_string, request
import os
import io
try:
    import PyPDF2
except: PyPDF2=None
try:
    import docx
except: docx=None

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
    result=None
    if request.method=="POST":
        f=request.files["resume"]
        name=f.filename.lower()
        data=f.read()
        text=""
        if name.endswith(".pdf") and PyPDF2:
            r=PyPDF2.PdfReader(io.BytesIO(data))
            text=" ".join([(p.extract_text() or "") for p in r.pages])
        elif name.endswith(".docx") and docx:
            d=docx.Document(io.BytesIO(data))
            text=" ".join([p.text for p in d.paragraphs])
        else:
            text=data.decode("utf-8", errors="ignore")
        clean = text.lower().replace(" ", "").replace("\n", "")
        found = [s for s in SKILLS if s.lower().replace(" ", "") in clean]
        missing = [s for s in SKILLS if s.lower().replace(" ", "") not in clean]
        score=int(len(found)/len(SKILLS)*100)
        result={"score":score,"found":", ".join(found) or "None","missing":", ".join(missing) or "None - All Found!"}
    return render_template_string(HTML, result=result)
import os
if __name__=="__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
