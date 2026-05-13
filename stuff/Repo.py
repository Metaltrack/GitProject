from stuff import Loader, Task, User
import json
import google.generativeai as genai

class Repo():
    Name :str
    Url :str
    HtmlUrl :str
    CommitUrl :str
    Tasks :Task.Task = []
    PercentComplete :int

    def GetLatestCommit(self):
        loader = Loader.Loader()

        raw_commits = json.loads(loader.Call(self.CommitUrl))
        print(raw_commits[0].get("url"))
        return loader.Call(raw_commits[0].get("url"))

    def CreateTask(self, name :str, goal :str):
        task = Task.Task(name, goal)
        self.Tasks.append(task)

    def CheckTask(self, task :Task.Task):
        latest_commit = self.GetLatestCommit()
        
        prompt = """
        {
          "contents": [{
            "parts":[{"text": "
                You are to view the given GITHUB Commit and do the following steps:
                    - Check if the commit completes the assigned task or not
                    - If task is completed then respond with status: completed
                    - If task is NOT completed then respond with status: pending
                    - status can be (completed / pending)

                Return response in JSON format;
                example output- {"status": "pending", "analysis":"Player movement yet to be added"}
                
                Task- """ + task.Goal + """;
                
                commit- """ + latest_commit + """;
            "}]
          }]
        }
        """

        genai.configure(api_key="AIzaSyAHJl04n6yfYECUsr5k49dQ4Hv52brblD4") #Remeber to REMOVE THIS KEY and put it in .env file

        model = genai.GenerativeModel("gemini-3-flash-preview")
        response = model.generate_content(prompt)
        print(response.text)


    def __init__(self, name :str, repo_url :str, username :str, html_url :str):
        self.Name = name
        self.Url = repo_url
        self.HtmlUrl = html_url
        self.CommitUrl = f"https://api.github.com/repos/{username}/{self.Name}/commits"

