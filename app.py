from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__, template_folder=".", static_folder=".", static_url_path="")


@app.route("/")
def home():

    projects = [
        {
            "title": "Adaptive RCA",
            "description": "Transaction failure root cause analysis using Python, Streamlit, SQLite, NetworkX and machine learning.",
            "link": "https://adaptivercafinal-husaxwmwbztut8yktv9sbk.streamlit.app/"
        },
        {
            "title": "CIN & LLPIN Checker",
            "description": "A browser-based CIN and LLPIN validation and decoding tool built using HTML, CSS and JavaScript.",
            "link": "https://anjelina-princy14.github.io/cin-llpin-checker/"
        },
        {
            "title": "LinkedIn Job Scraper",
            "description": "A Python automation project for scraping job listings.",
            "link": "https://github.com/Anjelina-princy14/linkedin-job-scraper"
        },
        {
            "title": "Flask REST API",
            "description": "A REST API built using Python Flask to perform CRUD operations on user data.",
            "link": "https://github.com/Anjelina-princy14/Build-a-REST-API-with-Flask"
        }
    ]

    return render_template(
        "index.html",
        name="Anjelina Princy A",
        role="Aspiring AI Full Stack Engineer",
        projects=projects
    )


@app.route("/contact", methods=["POST"])
def contact():

    name = request.form.get("name", "")
    email = request.form.get("email", "")
    message = request.form.get("message", "")

    print("\nNew Contact Form Submission")
    print("---------------------------")
    print("Name:", name)
    print("Email:", email)
    print("Message:", message)

    return redirect(url_for("contact_success"))


@app.route("/contact-success")
def contact_success():

    return render_template("contact_success.html")


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False
    )
