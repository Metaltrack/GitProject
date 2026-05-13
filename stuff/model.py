from ast import List
from pydantic import BaseModel, ConfigDict
from stuff import Repo

class task(BaseModel):
    Name :str = None
    Goal :str = None
    Completion :bool = False

class repo(BaseModel):
    Name :str
    Url :str
    HtmlUrl :str
    CommitUrl :str
    Tasks :list[task] = []
    PercentComplete :int = None

class user(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)
    Name :str
    Url :str
    RepoUrl :str
    RepoList :list[repo] = []

class username(BaseModel):
    name :str
