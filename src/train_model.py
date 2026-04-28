import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from preprocess import load_data, preprocess

# Load & preprocess
df = load_data("../data/sample_logs.csv")
X, y = preprocess(df)

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Train model
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

# Save model
with open("../models/model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained and saved.")