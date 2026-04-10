# GitHub API Client

A simple Python client for interacting with the GitHub API.

## Features
- Authenticate with GitHub using Personal Access Tokens
- Get user information
- List repositories
- Create issues
- Basic rate limit handling

## Installation
```bash
pip install -r requirements.txt
```

## Usage
```python
from github_client import GitHubClient

# Initialize with your token
client = GitHubClient("your_personal_access_token")

# Get your user info
user = client.get_user()
print(f"Hello, {user['login']}!")

# List your repositories
repos = client.list_repositories()
for repo in repos:
    print(f"- {repo['name']}")
```

## Development
1. Clone this repository
2. Install dependencies: `pip install -r requirements.txt`
3. Get a Personal Access Token from github.com/YabDab137/settings/tokens
4. Replace "your_personal_access_token" with your actual token
5. Run the example: `python example.py`

## License
MIT