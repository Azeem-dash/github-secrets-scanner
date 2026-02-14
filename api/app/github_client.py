import os
from github import Github, GithubIntegration

class GitHubClient:
    def __init__(self, app_id: int, private_key: str):
        self.integration = GithubIntegration(app_id, private_key)

    def get_token(self, installation_id: int) -> str:
        """Fetch an installation access token for a specific GitHub Org/User."""
        return self.integration.get_access_token(installation_id).token

    def get_repo_client(self, installation_id: int, repo_name: str):
        """Get a PyGithub Repository instance authenticated for a specific installation."""
        token = self.get_token(installation_id)
        g = Github(token)
        return g.get_repo(repo_name)
