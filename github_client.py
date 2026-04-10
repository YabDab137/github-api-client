import requests
from typing import Dict, List, Optional, Any


class GitHubClient:
    """A simple client for the GitHub REST API."""

    def __init__(self, token: str):
        """Initialize the GitHub client.

        Args:
            token: GitHub Personal Access Token
        """
        self.token = token
        self.base_url = "https://api.github.com"
        self.headers = {
            "Authorization": f"token {token}",
            "Accept": "application/vnd.github.v3+json",
            "User-Agent": "GitHubAPIClient/1.0"
        }

    def _make_request(self, method: str, endpoint: str, **kwargs) -> Any:
        """Make an HTTP request to the GitHub API.

        Args:
            method: HTTP method (GET, POST, etc.)
            endpoint: API endpoint (e.g., '/user')
            **kwargs: Additional arguments to pass to requests

        Returns:
            JSON response from the API

        Raises:
            requests.exceptions.RequestException: For HTTP errors
        """
        url = f"{self.base_url}{endpoint}"
        response = requests.request(method, url, headers=self.headers, **kwargs)
        response.raise_for_status()
        return response.json()

    def get_user(self, username: Optional[str] = None) -> Dict[str, Any]:
        """Get information about a GitHub user.

        Args:
            username: GitHub username. If None, returns authenticated user.

        Returns:
            User information as a dictionary
        """
        endpoint = f"/user" if username is None else f"/users/{username}"
        return self._make_request("GET", endpoint)

    def list_repositories(self, username: Optional[str] = None,
                         type: str = "all") -> List[Dict[str, Any]]:
        """List repositories for a user.

        Args:
            username: GitHub username. If None, returns repos for authenticated user.
            type: Type of repositories to return (all, owner, member)

        Returns:
            List of repository dictionaries
        """
        if username is None:
            endpoint = "/user/repos"
        else:
            endpoint = f"/users/{username}/repos"

        params = {"type": type, "sort": "updated", "per_page": 100}
        return self._make_request("GET", endpoint, params=params)

    def create_issue(self, owner: str, repo: str, title: str,
                    body: Optional[str] = None) -> Dict[str, Any]:
        """Create an issue in a repository.

        Args:
            owner: Repository owner username
            repo: Repository name
            title: Issue title
            body: Issue body (optional)

        Returns:
            Created issue information as a dictionary
        """
        endpoint = f"/repos/{owner}/{repo}/issues"
        data = {"title": title}
        if body is not None:
            data["body"] = body

        return self._make_request("POST", endpoint, json=data)

    def get_rate_limit(self) -> Dict[str, Any]:
        """Get current rate limit status.

        Returns:
            Rate limit information as a dictionary
        """
        return self._make_request("GET", "/rate_limit")


def example_usage():
    """Example usage of the GitHubClient."""
    # NOTE: Replace with your actual token or use environment variable
    # For security, consider using os.environ.get('GITHUB_TOKEN') instead
    TOKEN = "your_github_personal_access_token_here"

    client = GitHubClient(TOKEN)

    try:
        # Get authenticated user info
        user = client.get_user()
        print(f"Authenticated as: {user['login']}")

        # Show rate limit
        rate_limit = client.get_rate_limit()
        print(f"Rate limit remaining: {rate_limit['resources']['core']['remaining']}")

        # List repositories
        repos = client.list_repositories()
        print(f"\nYour repositories ({len(repos)}):")
        for repo in repos[:5]:  # Show first 5
            print(f"  - {repo['name']} ({'private' if repo['private'] else 'public'})")

    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        print("Make sure you've replaced TOKEN with a valid GitHub Personal Access Token")


if __name__ == "__main__":
    example_usage()