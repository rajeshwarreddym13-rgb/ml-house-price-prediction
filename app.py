from flask import Flask,request,render_template
from predict import predict
app=Flask(__name__)
@app.route("/",methods=["GET","POST"])
def home():
    if request.method=="POST":
        area=float(request.form["area"])
        bedrooms=int(request.form["bedrooms"])
        return str(predict([area,bedrooms]))
    return render_template("index.html")
if __name__=="__main__":
    app.run()
