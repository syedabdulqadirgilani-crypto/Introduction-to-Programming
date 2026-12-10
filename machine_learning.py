!pip install pandas scikit-learn
# ==========================================
# BONUS: TITANIC MACHINE LEARNING
# ==========================================

# Import pandas for working with datasets.
import pandas as pd

# Import train_test_split to divide the dataset.
from sklearn.model_selection import train_test_split

# Import RandomForestClassifier for machine learning.
from sklearn.ensemble import RandomForestClassifier

# Import accuracy_score to measure model accuracy.
from sklearn.metrics import accuracy_score

# Read the Titanic training dataset.
data = pd.read_csv("train.csv")

# Select useful input columns.
features = ["Pclass", "Sex", "SibSp", "Parch", "Fare", "Age"]

# Create the input data.
X = data[features].copy()

# Create the target output.
y = data["Survived"]

# Convert male and female into numbers.
X["Sex"] = X["Sex"].map({"male": 0, "female": 1})

# Fill missing age values with the average age.
X["Age"] = X["Age"].fillna(X["Age"].median())

# Fill missing fare values with the average fare.
X["Fare"] = X["Fare"].fillna(X["Fare"].median())

# Divide the data into training and testing parts.
X_train, X_valid, y_train, y_valid = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create a Random Forest model.
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train the model using training data.
model.fit(X_train, y_train)

# Predict survival using testing data.
predictions = model.predict(X_valid)

# Calculate model accuracy.
accuracy = accuracy_score(y_valid, predictions)

# Print the model accuracy.
print("Model Accuracy:", accuracy)
