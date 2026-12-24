
from sklearn.datasets import load_iris

def test_dataset_loading():
    iris = load_iris()

    assert iris.data is not None
    assert iris.target is not None

def test_dataset_records():
    iris = load_iris()

    assert len(iris.data) == 150

def test_dataset_features():
    iris = load_iris()

    assert iris.data.shape[1] == 4

def test_dataset_classes():
    iris = load_iris()

    assert len(set(iris.target)) == 3