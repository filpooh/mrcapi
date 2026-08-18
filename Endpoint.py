from unittest import case

from fastapi import FastAPI,BackgroundTasks
from typing import List
from utility import Utility
from regression import Regression
from pydantic import BaseModel
import json
import os
#avvio
#python -m uvicorn Endpoint:app --reload --host 127.0.0.1 --port 8000 
class DataRequest(BaseModel):
    data: List[List[str]]
    type: int
    fileName: str
    userId: str
    headerId : List[int]
    id: int
    operation: int

#0 regression
#1 status
app = FastAPI()
#python -m uvicorn Endpoint:app --reload --host 127.0.0.1 --port 8000
'''python -m uvicorn Endpoint:app --reload --host 127.0.0.1 --port 8000
'''
@app.post("/Data")
def Data(req: DataRequest):
    print("Ricevuto tipo:",str(req.type))
    data = Utility.PrepDf(req.data)
    print("modificato\n",data)
    return {"msg": "Data received", "status": 200}

def RegressionType(data: List[List[str]], type: int,fileName: str, userId: str,headerId: List[int], id: int):
    data = Utility.PrepDf(data)
    if type == 1:
        print("regressione lineare")
        result = Regression.Linear(data,headerId,fileName,userId,id)
        result_path = f"models/{userId}/{fileName}_{id}/stat.json"
        os.makedirs(os.path.dirname(result_path), exist_ok=True)
        with open(result_path, "w") as f:
            json.dump(result, f)
    elif type == 2:
        return Regression.Polynomial(data,fileName,userId)
    else:
        raise ValueError("Tipo non valido")

@app.post("/start-task")
def start_task(req: DataRequest, background: BackgroundTasks):
    print(DataRequest)
    match(req.operation):
        case 0:
            background.add_task(RegressionType, req.data, req.type,req.fileName,req.userId,req.headerId,req.id)
        case 1:
            background.add_task(Utility.CheckModelStatus, req.id, req.userId, req.fileName)
        case 2:
            pass;
    return {"msg": "Task avviato", "status": 200}
@app.post("/GetModelStatus")
def GetModelStatus(req: DataRequest):
    print("Ricevuto")
    print(req.id)
    print(req.userId)
    print(req.fileName)
    result = Utility.CheckModelStatus(req.id,req.userId,req.fileName)
    print("Result:",result)
    return {"msg": "Data received", "status": 200,"data":result}
@app.post("/GetModelImgs")
def GetModelImgs(req: DataRequest):
    result = Utility.GetImgsModel(req.id, req.userId, req.fileName)
    return result
@app.post("/CheckModelStatus")
def CheckModelStatus(req: DataRequest):
    return Utility.CheckModelStatus( req.id, req.userId, req.fileName)
    