from flask import Flask, render_template, request
import pickle
import numpy as np
app = Flask(__name__)
with open("model.pkl","rb") as f:
    model =pickle.load(f)

mapping_dict = {
    "status":{
        3:"Kelas 3 (Kualitas Sedang)",
        4: "Kelas 4 (Tercemar)"
    }
}

@app.route('/')
def Home():
    return render_template("index.html")

@app.route('/result',methods=['POST'])
def result():
    try:
        features = [
            float(request.form['Temperatur ']),
            float(request.form['TDS']),
            float(request.form['TSS']),
            float(request.form['pH']),
            float(request.form['BOD']),
            float(request.form['COD']),
            float(request.form['DO']),
            float(request.form['CurahHujan'])
        ]
        prediction = model.predict([features])[0]
        predicted_status = mapping_dict['status'][prediction]

        return render_template('index.html',prediction_text=f"Predicted Status: {predicted_status}")
    except Exception as e:
        return render_template('index.html',prediction_text=f"Error:{str(e)}")
    
if __name__ == "__main__":
    app.run(debug=True)

