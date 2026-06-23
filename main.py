'''
import joblib
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load Dataset
data = pd.read_csv("dataset/ai4i2020.csv")

# Convert Type column
encoder = LabelEncoder()
data['Type'] = encoder.fit_transform(data['Type'])

# Remove useless columns
data = data.drop(['UDI', 'Product ID'], axis=1)

# Features and Target
X = data[
    [
        'Type',
        'Air temperature [K]',
        'Process temperature [K]',
        'Rotational speed [rpm]',
        'Torque [Nm]',
        'Tool wear [min]'
    ]
]

y = data['Machine failure']

print(X.columns)

print(X.shape)

# Split Data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train Model
model = RandomForestClassifier(random_state=42)

model.fit(X_train, y_train)
joblib.dump(model, "machine_failure_model.pkl")

print("Model Saved Successfully")

# Predictions
predictions = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, predictions)

print("Accuracy:", accuracy)

from sklearn.metrics import confusion_matrix

cm = confusion_matrix(y_test, predictions)

print(cm)

from sklearn.metrics import classification_report

print(classification_report(y_test, predictions))

import pandas as pd

importance = pd.DataFrame({
    'Feature': X.columns,
    'Importance': model.feature_importances_
})

importance = importance.sort_values(
    by='Importance',
    ascending=False
)

print(importance)

import matplotlib.pyplot as plt

importance.plot(
    x='Feature',
    y='Importance',
    kind='bar'
)

plt.title("Feature Importance")
plt.tight_layout()

plt.savefig("graphs/feature_importance.png")

plt.show()
'''

import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("dataset/ai4i2020.csv")

data['Machine failure'].value_counts().plot(kind='bar')

plt.title("Machine Failure Count")
plt.xlabel("Failure")
plt.ylabel("Count")

plt.savefig("graphs/failure_distribution.png")

plt.show()