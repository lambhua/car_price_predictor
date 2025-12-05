
from flask import Flask,render_template
app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html',car_name=car_name,company=company,fuel_type=fuel_type,year=year)

import pandas as pd
import pickle

from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import make_column_transformer

car=pd.read_csv("Cleaned Car.csv")
x=car.drop(columns='price')
ohe=OneHotEncoder()
ohe.fit(x[['name','company','fuel_type']])
model=pickle.load(open('LinearRegressionModel.pkl','rb'))
column_trans=make_column_transformer((OneHotEncoder(categories=ohe.categories_),['name','company','fuel_type']),remainder='passthrough')
car_name=sorted(car['name'].unique())
company=sorted(car['company'].unique())
fuel_type=sorted(car['fuel_type'].unique())
year=sorted(car['year'].unique(),reverse=True)
def predict(g):
    g = pd.DataFrame(
        {"name": "name", "company": "company", "year":year, "kms_driven": kms_driven, "fuel_type": "fuel_type"},index=[0])
    return pipe.predict(g)[0]



if __name__ == '__main__':
    app.run()
# See PyCharm help at https://www.jetbrains.com/help/pycharm/
