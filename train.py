from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
import joblib

# cargar dataset
iris = load_iris()

X = iris.data
y = iris.target

# crear modelo
model = RandomForestClassifier()

# entrenar
model.fit(X, y)

# guardar modelo
joblib.dump(model, "model.pkl")

print("Modelo guardado correctamente.")