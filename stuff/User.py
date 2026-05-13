from doctest import REPORTING_FLAGS
from stuff import Repo
from stuff import Loader

class User():
    Name :str
    Url :str
    RepoUrl :str
    RepoList :Repo.Repo = []

    def GenerateUrl(self):
        self.Url = f"https://api.github.com/users/{self.Name}"
        self.RepoUrl = f"https://api.github.com/users/{self.Name}/repos"

    def GetRepos(self):
        print("Getting Repos...")
        loader = Loader.Loader()

        self.RepoList = loader.GetRepos(self.RepoUrl, self)

    def __init__(self, name :str):
        self.Name = name
        self.GenerateUrl()
        self.GetRepos()
