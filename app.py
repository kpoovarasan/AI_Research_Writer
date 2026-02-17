import markdown
from flask import Flask, render_template, request
from utils.llm_setup import get_llm
from crew.crew_setup import create_crew

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        topic = request.form["topic"]
        llm = get_llm()
        crew = create_crew(llm, topic)

        crew_output = crew.kickoff()

        # 🔥 Extract text from CrewOutput
        text_output = crew_output.raw

        # Convert Markdown → HTML
        result = markdown.markdown(text_output)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
