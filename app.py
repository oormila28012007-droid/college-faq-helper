
import os
from flask import Flask, render_template, request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates")
)

print("Project Path:", BASE_DIR)
print(
    "HTML FILE EXISTS:",
    os.path.exists(
        os.path.join(BASE_DIR, "templates", "index.html")
    )
)

@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    result = None

    if request.method == "POST":
        question = request.form.get("question", "").strip()

        if question:
            result = {
                "answer": "You asked: " + question,
                "mode": "faq",
                "source": None
            }

    return render_template(
        "index.html",
        question=question,
        result=result
    )


if __name__ == "__main__":
    app.run(debug=True)
