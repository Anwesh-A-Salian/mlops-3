from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib


def train_model():
    """Train an Iris classifier, save it, and return test accuracy."""
    iris = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(
        iris.data,
        iris.target,
        test_size=0.2,
        random_state=42,
        stratify=iris.target,
    )

    model = LogisticRegression(max_iter=200)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)

    joblib.dump(model, "iris_model.joblib")
    print("Model training completed.")
    print(f"Test accuracy: {accuracy:.2f}")
    print("Saved model: iris_model.joblib")

    return accuracy


if __name__ == "__main__":
    train_model()
