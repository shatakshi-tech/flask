from flask import Flask

app= Flask(__name__) # hamare liye ek website create kardo

@app.route("/") # jab bhi koi homepage visit karega tb apko yeh jo ab iske niche code hoga wo dikhana h

def home():   #jab bhi koi home page pe aega yeh function chl jaega
    return "hello user! this is my first flask app"