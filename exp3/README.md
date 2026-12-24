# Automating ML Model Testing and Training Using GitHub Actions

## Aim
To implement a simple CI workflow that automatically tests and trains an Iris
flower classification model whenever code is pushed to GitHub or a pull request
is created for the `main` branch.

## Requirements
- Python 3.11 or later
- Git
- A GitHub account
- Internet access for installing packages and running GitHub Actions

## Project files
- `train.py` — trains a Logistic Regression model using the Iris dataset.
- `test_model.py` — checks that the model achieves at least 80% test accuracy.
- `requirements.txt` — lists the Python dependencies.
- `.github/workflows/ml-ci.yml` — defines the GitHub Actions automation.

## Run locally (Windows Command Prompt)
Open Command Prompt in this project folder and run:

```cmd
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python train.py
pytest -v
```

The training program saves `iris_model.joblib` in the project folder.
The model file is generated when you run the training program; it is not
required to be committed to GitHub.

## Run through GitHub Actions
1. Create a new, empty repository on GitHub named `iris-ml-cicd`.
2. In Command Prompt, change directory to this project folder.
3. Run the following commands:

```cmd
git init
git add .
git commit -m "Add Iris ML CI pipeline"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/iris-ml-cicd.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. If Git asks you to sign in,
complete the authentication prompt.

4. Open your GitHub repository and select the **Actions** tab.
5. Open **ML CI Pipeline** to see the automated dependency installation,
   test execution, and model training steps.

## Demonstrating a failed test
Temporarily change the assertion in `test_model.py` from `0.80` to `1.01`.
Run `pytest -v` locally to confirm that the test fails. Commit and push that
change to see GitHub Actions report a failed test. Then restore the threshold
to `0.80`, commit, and push again.

## What this experiment demonstrates
- **Continuous Integration (CI):** GitHub Actions automatically installs
  dependencies and runs tests when code is pushed or a pull request is opened.
- **Automated ML training:** The workflow trains the model only after tests pass.
- **Not included:** This basic experiment does not deploy the trained model
  to a production server or cloud endpoint.
