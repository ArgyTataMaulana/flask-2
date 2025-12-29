from flask import Flask, render_template, request
app = Flask(__name__)

@app.route("/")
def index():
   return render_template("index.html")

@app.route("/inputNama")
def index2():
   return render_template("index2.html")

@app.route("/tampilNama")
def index3():
   name= request.args.get("nama_mhs", "flask 2")
   return render_template("index3.html", name1=name)

if __name__ == '__main__':
   app.run(debug = True)