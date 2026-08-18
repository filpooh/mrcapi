from datetime import datetime, timezone
import numpy as np
import pandas as pd
import os
os.environ["MPLBACKEND"] = "Agg"   # <-- FORZA AGG PRIMA DI TUTTO
import matplotlib
matplotlib.use("Agg")              
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error

class Regression:
    @staticmethod
    def Linear(data,headerId,fileName,userId,id):
        # === TIMESTAMP INIZIALE ===
        start_time = datetime.now(timezone.utc)
        print("DATAFRAME RICEVUTO:\n", data)

        print("inizio la regressione a " + str(start_time))

        # === HEADER DAL DATAFRAME ===
        headers = data.columns.tolist()

        # === SELEZIONE COLONNE TRAMITE headerId ===
        selected_headers = [headers[i] for i in headerId]
        print(selected_headers)
        print(headerId)

        if len(selected_headers) < 2:
            raise ValueError("Servono almeno due colonne: X e y")
        if len(selected_headers) > 2:
            raise ValueError("Sono state inviate più di due colonne")

        X_col = selected_headers[0]
        y_col = selected_headers[1]

        # === CONVERSIONE AUTOMATICA ===
        try:
            data[X_col] = pd.to_numeric(data[X_col], errors='coerce')
        except Exception:
            raise ValueError(f"La colonna X '{X_col}' contiene valori non numerici.")
            return {"status": 400, "msg": f"La colonna X '{X_col}' contiene valori non numerici."}
        # y deve essere numerica
        try:
            data[y_col] = pd.to_numeric(data[y_col], errors='coerce')
        except Exception:
            raise ValueError(f"La colonna y '{y_col}' contiene valori non numerici.")   
            # data = data.apply(pd.to_datetime, errors='ignore')

        # === COSTRUZIONE ARRAY ===
        X = data[[X_col]].to_numpy()
        y = data[y_col].to_numpy()
        

        # === MODELLO ===
        lr = LinearRegression()
        lr.fit(X, y)

        # === PREVISIONE PER GRAFICO ===
        x_range = np.linspace(X.min(), X.max(), 100).reshape(-1, 1)
        y_pred_line = lr.predict(x_range)

        # === STATISTICHE ===
        y_pred = lr.predict(X)

        r2 = r2_score(y, y_pred)
        mse = mean_squared_error(y, y_pred)
        rmse = np.sqrt(mse)
        coef = lr.coef_[0]
        intercept = lr.intercept_

        # === TIMESTAMP FINALE ===
        end_time = datetime.now(timezone.utc)
        duration = (end_time - start_time).total_seconds()

        print(f"Regressione finita a {end_time}\nImpiegato {duration}")

        # === CREAZIONE DIRECTORY MODELLO ===
        base_dir = f"models/{userId}/{fileName}_{id}"
        os.makedirs(base_dir, exist_ok=True)

        # === SALVATAGGIO MODELLO ===
        model_path = os.path.join(base_dir, "model.npy")
        np.save(model_path, {"coef": coef, "intercept": intercept})

        # === SALVATAGGIO GRAFICO ===
        plt.figure(figsize=(8, 5))
        plt.plot(data[X_col], data[y_col], 'ro', label="Dati reali")
        plt.plot(x_range, y_pred_line, 'b-', label="Retta di regressione")
        plt.xlabel(X_col)
        plt.ylabel(y_col)
        plt.title(f"Regressione lineare: {X_col} vs {y_col}")
        plt.legend()
        plt.grid(True)

        graph_path = os.path.join(base_dir, "grafico_regressione.png")
        plt.savefig(graph_path)
        plt.close()

        # === RISULTATO ===
        return {
            "status": 200,
            "msg": "Modello lineare generato",
            "model_path": model_path,
            "graph_path": graph_path,
            "stats": {
                "r2": r2,
                "mse": mse,
                "rmse": rmse,
                "coef": coef,
                "intercept": intercept,
                "start_time": start_time.isoformat(),
                "end_time": end_time.isoformat(),
                "duration_seconds": duration,
                "used_columns": selected_headers
            }
    }
    @staticmethod
    def Polynomial():
        pass