from flask import Flask, render_template, request

app = Flask(__name__)

#create a flask list
tasks = []

# Create a route 
@app.route("/", methods = ["Get", "Post"])

def todo():
    if request.method == "POST":
        task = request.form["task"]
        tasks.append(task)

    return render_template("to-do.html", tasks = tasks)

# run the app
if __name__ == "__main__":
    app.run(debug = True)