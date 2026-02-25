import joblib
import numpy as np

model = joblib.load("model.joblib")

sample = np.array([[5]])
pred = model.predict(sample)

print(f"Predicted score for 5 study hours: {pred[0]:.2f}")