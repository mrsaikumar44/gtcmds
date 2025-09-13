import pandas as pd

# List of Git/GitHub commands with descriptions
git_commands = [
    ("git config --global user.name \"Your Name\"", "Set your Git username (one-time setup)"),
    ("git config --global user.email \"your@email.com\"", "Set your Git email (one-time setup)"),
    ("git init", "Initialize a new Git repository locally"),
    ("git clone <repository-url>", "Clone an existing GitHub repository"),
    ("touch README.md", "Create a new file (example: README)"),
    ("git status", "Check the status of your files"),
    ("git add .", "Stage all changes for commit"),
    ("git add filename", "Stage a specific file"),
    ("git commit -m \"Your commit message\"", "Commit staged changes with a message"),
    ("git remote add origin <repo-url>", "Connect local repo to remote GitHub repository"),
    ("git push -u origin main", "Push code to GitHub and set upstream"),
    ("git push", "Push changes to the remote repository"),
    ("git pull origin main", "Pull latest changes from GitHub"),
    ("git checkout -b new-branch-name", "Create and switch to a new branch"),
    ("git checkout main", "Switch back to the main branch"),
    ("git merge new-branch-name", "Merge a branch into the current branch"),
    ("git branch -d branch-name", "Delete a local branch"),
    ("git push origin --delete branch-name", "Delete a remote branch"),
    ("git log --oneline", "View a simplified commit log"),
    ("git log", "View full commit history"),
]

# Create a DataFrame
df = pd.DataFrame(git_commands, columns=["Command", "Description"])

# Save to Excel
df.to_excel("GitHub_Commands_CheatSheet.xlsx", index=False)