from sklearn.linear_model import LinearRegression
import numpy as np
import joblib

# Study hours vs scores dataset
hours = np.array([1,2,3,4,5,6,7,8,9]).reshape(-1,1)
scores = np.array([10,20,30,40,50,60,70,80,90])

model = LinearRegression()
model.fit(hours, scores)

joblib.dump(model, "model.joblib")
print("Model trained and saved!")