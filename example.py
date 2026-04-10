"""
Example script demonstrating the GitHub API client usage.
Remember to replace the token with your actual GitHub Personal Access Token
or better yet, use environment variables for security.
"""

import os
from github_client import GitHubClient

def main():
    # Get token from environment variable (recommended) or replace below
    # For security, do not hardcode tokens in source code!
    token = os.environ.get('GITHUB_TOKEN')

    if not token:
        print("Warning: GITHUB_TOKEN environment variable not set.")
        print("For demonstration, using placeholder token.")
        print("Replace with your actual token or set GITHUB_TOKEN env var.")
        token = "your_github_personal_access_token_here"

    client = GitHubClient(token)

    try:
        # Get authenticated user info
        print("Fetching user information...")
        user = client.get_user()
        print(f"✓ Authenticated as: {user['login']} ({user['name']})")
        print(f"  Public repos: {user['public_repos']}")
        print(f"  Followers: {user['followers']}")

        # Show rate limit
        print("\nChecking rate limit...")
        rate_limit = client.get_rate_limit()
        core = rate_limit['resources']['core']
        print(f"✓ Rate limit: {core['remaining']}/{core['limit']} remaining")

        # List your repositories
        print("\nFetching your repositories...")
        repos = client.list_repositories()
        print(f"✓ Found {len(repos)} repositories:")

        # Show first 5 repos
        for i, repo in enumerate(repos[:5], 1):
            visibility = "🔒 Private" if repo['private'] else "🌐 Public"
            print(f"  {i}. {repo['name']} {visibility}")
            if repo['description']:
                print(f"     {repo['description']}")

        if len(repos) > 5:
            print(f"  ... and {len(repos) - 5} more")

        # Example: Create an issue in a test repository (uncomment to use)
        # if repos:
        #     test_repo = repos[0]['name']
        #     owner = user['login']
        #     print(f"\nCreating test issue in {owner}/{test_repo}...")
        #     issue = client.create_issue(
        #         owner=owner,
        #         repo=test_repo,
        #         title="Test issue from GitHub API Client",
        #         body="This is a test issue created by the example script.\n\nIt demonstrates the create_issue functionality."
        #     )
        #     print(f"✓ Created issue: #{issue['number']} - {issue['title']}")

    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nTroubleshooting tips:")
        print("1. Make sure your GitHub Personal Access Token is valid")
        print("2. Check that the token has the 'repo' scope for private repos")
        print("3. Verify you have internet connectivity")
        print("4. For security, use environment variables:")
        print("   export GITHUB_TOKEN='your_actual_token_here'")
        print("   python example.py")

if __name__ == "__main__":
    main()