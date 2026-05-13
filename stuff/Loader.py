import json
from urllib import response
import requests

from stuff import User
from stuff import Repo

class Loader():
    def Call(self, url :str):
        print("Calling...")

        response = requests.get(url)
        return response.text

    def __init__(self):
        pass

    def GetRepos(self, repo_url :str, user):
        response = self.Call(repo_url)
        repos = []
        data = json.loads(response)
        
        for repo in data:
            repo_class = Repo.Repo(repo.get("name"), repo.get("url"), user.Name, repo.get("html_url"))
            repos.append(repo_class)

        return repos
