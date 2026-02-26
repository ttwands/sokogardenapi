from flask import *


# initialize your flask application
app=Flask(__name__)

# create route
@app.route("/api/home")
def home():
    return jsonify({"Message":"Welcome to home Api"})

# create the product route
@app.route("/api/product")
def product():
    return jsonify({"message":"Welcome to our products Api"})

# create the services route
@app.route("/api/services")
def services():
    return jsonify({"message":"Welcome to our services Api"})



# route for adding two numbers
@app.route("/api/calc",methods=["POST"])
def calc():
    # request the data 
    num1=request.form["num1"]
    num2=request.form["num2"]

    sum=int(num1)+int(num2)

    return jsonify({"answer":sum})


# route for multiplying two numbers
@app.route("/api/mult",methods=["POST"])
def mult():
    #request the data
    num1=request.form["num1"]
    num2=request.form["num2"]

    product=int(num1)*int(num2)

    return jsonify({"answer":product})





app.run(debug=True)
