# Publish on GitHub

1. Extract the ZIP. On GitHub, create a repository named `brand-strategy-playbook` (choose public or private). Do not initialise a README if pushing from the command line.
2. Open a terminal inside the extracted folder, where README.md is located.
3. Run the following commands, replacing `YOUR-USERNAME` with your GitHub username:

```bash
git init
git add .
git commit -m "Add brand strategy playbook v1.0"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/brand-strategy-playbook.git
git push -u origin main
```

Authenticate with GitHub when prompted. Alternatively, use GitHub Desktop to create a repository from the extracted folder and publish it. Browser upload may omit hidden folders; use Git or GitHub Desktop to retain the workflow and .gitignore.

Review the repository before publishing, especially attribution and licence. No remote repository has been created by this package.
