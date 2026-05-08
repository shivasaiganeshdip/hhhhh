from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

app = Flask(__name__)
CORS(app)

# dummy data (replace with real heart.csv)
data = pd.DataFrame([[1,2],[3,4]], columns=["a","b"])
X = data
y = [0,1]

model = RandomForestClassifier()
model.fit(X,y)

@app.route('/predict', methods=['POST'])
def predict():
features = request.json
prediction = model.predict([features[:2]])[0]
return jsonify({"result": str(prediction)})

if __name__ == "__main__":
app.run(port=5000)