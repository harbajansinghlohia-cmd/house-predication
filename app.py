from flask import Flask, render_template, request
from model import predict_price

app = Flask(__name__)

@app.route('/', methods=['GET','POST'])
def home():
    price = None
    
    if request.method == 'POST':
        area = int(request.form['area'])
        bedrooms = int(request.form['bedrooms'])
        bathrooms = int(request.form['bathrooms'])

        price = predict_price(area, bedrooms, bathrooms)

    return render_template('index.html', price=price)

if __name__ == '__main__':
    app.run(debug=True)