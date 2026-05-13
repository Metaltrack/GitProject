from ast import main
from typing import Collection
from stuff import User
import fastapi
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import pymongo
from stuff.model import user, username, repo, task

# user = User.User("Metaltrack")
# user.RepoList[2].CreateTask("test_task", "Implementing a payment method")
# user.RepoList[2].CheckTask(user.RepoList[2].Tasks[0])

app = fastapi.FastAPI()

origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

monog_client = pymongo.MongoClient("mongodb://localhost:27017/")
DB = monog_client["test_database"]

@app.get("/test-db-conn")
def test_db_connection() -> None:
    try:
        print("Testing DB connection...")
        db_names = monog_client.list_database_names()

        if len(db_names) > 0:
            print("Connection successful")
        else:
            print("Connection Failed")
    except Exception as err:
        raise err
        return

#--POST--

@app.post("/user-create")
def create_user(user_data :username):
    try:
        print("creating user...")
        collection = DB.get_collection("GitCollection")
        
        if collection.find_one({"Name":user_data.name}) != None:
            return {"message":"user already exists"}

        main_user = User.User(user_data.name)
        user_model = user(
                Name=main_user.Name,
                Url=main_user.Url,
                RepoUrl=main_user.RepoUrl,
                RepoList=[repo(Name=r.Name, Url=r.Url, HtmlUrl=r.HtmlUrl, CommitUrl=r.CommitUrl,
                        Tasks=[task(Name=t.Name, Goal=t.Goal, Completion=t.Completion) for t in r.Tasks]
                    ) for r in main_user.RepoList],
            )

        collection.insert_one(user_model.model_dump())

        return {"message": "User created successfully!"}
    except Exception as err:
        raise err
        return {"message": err}

@app.post("/user-update-repos")
def update_repos(user_data :username):
    try:
        print("Updating repositories")
        collection = DB.get_collection("GitCollection")

        if collection.find_one({"Name": user_data.name}) == None:
            return {"message":"User does not exist..."}

        

    except Exception as err:
        raise err
        return {"message":err}

#--GET--
@app.get("/user-repos")
def get_repos(name :str):
    try:
        print("returning repos...")
        collection = DB.get_collection("GitCollection")

        main_user = name

        result = collection.find_one({"Name": name}, {"_id":0, "RepoList":1})

        if not result:
            print("user got no repos...")
            return {"message":"User account does not have any repos"}

        return result

    except Exception as err:
        raise err
        return {"message": str(err)}


if __name__ == "__main__":
    uvicorn.run(app)
