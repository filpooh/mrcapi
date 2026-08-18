import pandas as pd
import numpy as np
import json
import os
import base64
class Utility:
    @staticmethod
    def PrepDf(data: List[List[str]]):
        if not data or len(data) < 2:
            raise ValueError("Data must contain at least one header row and one data row")
        headers = data[0]          # prima riga = header
        rows = data[1:]            # resto = dati
        df = pd.DataFrame(rows, columns=headers)
        return df
    @staticmethod
    def CheckModelStatus(id: int, userId: str, fileName: str):
        path = f"models/{userId}/{fileName}_{id}/stat.json"
        if os.path.exists(path):
            with open(path, "r") as f:
                return json.load(f)
        print(f"File {path} non trovato. oppure non pronto")
        return {"status": "not_ready"}
    @staticmethod
    def GetImgsModel(id: int, userId: str, fileName: str):
        folder = f"models/{userId}/{fileName}_{id}/"

        if not os.path.exists(folder):
            return {"status": "not_ready"}

        imgs = [
            f for f in os.listdir(folder)
            if f.lower().endswith(".png")
        ]

        if not imgs:
            return {
                "status": "not_found",
                "images": []
            }

        images = []

        for img in imgs:
            image_path = os.path.join(folder, img)

            if not os.path.isfile(image_path):
                continue

            with open(image_path, "rb") as f:
                image_data = base64.b64encode(f.read()).decode("utf-8")

            images.append({
                "name": img,
                "data": image_data
            })

        return {
            "status": "ready",
            "images": images
        }
