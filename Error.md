what was the error and how all can i resolve it

1. What was the error?
Your GitHub Actions workflow failed because it could not find the requirements.txt file.

The error message was:


text
ERROR: Could not open requirements file:
[Errno 2] No such file or directory: 'requirements.txt'

Error: Process completed with exit code 1.
Reason: Your project files were stored inside the exp3 folder, but GitHub Actions was searching for them in the main repository folder.

2. Why did this happen?
Your repository structure looked like this:

mlops-3 (main repository)

.github/workflows/

ml-ci.yml

exp3/

requirements.txt

train.py

test_model.py

README.md

GitHub Actions was executing:


bash
pip install -r requirements.txt
But the actual file was located at:


text
exp3/requirements.txt
Therefore, Python couldn't locate the file.

3. How can you resolve this error?
There are two possible solutions.

Solution 1: Change the working directory (recommended for your current structure)
Add this inside the jobs section of your YAML file:


yaml
defaults:
  run:
    working-directory: ./exp3
This tells GitHub Actions to execute commands inside the exp3 directory.

Your workflow will then find:

requirements.txt

train.py

test_model.py

Solution 2: Move project files to the root folder
Move these files out of exp3 and into the main repository:

train.py

test_model.py

requirements.txt

README.md

Your repository should then look like:


text
mlops-3/
│
├── train.py
├── test_model.py
├── requirements.txt
├── README.md
│
└── .github/
    └── workflows/
        └── ml-ci.yml
If you use this solution, you don't need the working-directory setting.

4. How to prevent this error in the future
Problem

Solution

requirements.txt not found

Check its location

train.py not found

Check the working directory

test_model.py not found

Check the project folder

ModuleNotFoundError

Install required dependencies

pytest command not found

Install pytest

Workflow not starting

Check YAML file location and branch

Git push rejected

Check remote repository and authentication

5. How your corrected MLOps pipeline works
Developer pushes code to GitHub

GitHub Actions starts workflow

Install Python dependencies

Run pytest automated test

If test passes
Train Iris ML model

Pipeline completed successfully

6. Answer for your MLOps laboratory viva
Question: What error did you encounter while executing GitHub Actions, and how did you resolve it?

Answer:

"During the execution of my MLOps experiment, GitHub Actions generated a FileNotFoundError because it could not locate the requirements.txt file. The issue occurred because my project files were stored inside the exp3 subfolder, while the workflow was executing commands from the root repository directory. I resolved this by configuring the working-directory property in the GitHub Actions YAML file to point to the exp3 folder. After correcting the directory, GitHub Actions could locate the required files and execute the pipeline."

My recommendation: Keep Solution 1 for now. It preserves your existing folder structure and requires only a small YAML modification.
