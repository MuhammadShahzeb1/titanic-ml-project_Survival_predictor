from flask import Flask, request, render_template
import pickle
import pandas as pd

import os
app = Flask(__name__, 
            static_folder=os.path.join(os.path.dirname(__file__), 'static'),
            template_folder=os.path.join(os.path.dirname(__file__), 'templates'))
# Load the saved model
with open("titanic_model.pkl", "rb") as f:
    model = pickle.load(f)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    # Get form data
    data = pd.DataFrame({
        "Pclass": [int(request.form["Pclass"])],
        "Age": [float(request.form["Age"])],
        "Fare": [float(request.form["Fare"])],
        "Sex_male": [int(request.form["Sex_male"])],
        "Embarked_Q": [int(request.form["Embarked_Q"])],
        "Embarked_S": [int(request.form["Embarked_S"])]
    })

    # Predict
    result = model.predict(data)
    output = "Survived! 🎉" if result[0] == 1 else "Did not survive 😢"

    return render_template("index.html", result=output)

if __name__ == "__main__":
    app.run(debug=True)