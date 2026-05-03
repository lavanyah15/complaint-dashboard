from fastapi import FastAPI
import pandas as pd

app = FastAPI()

df = pd.read_csv("complaints.csv")

@app.get("/")
def home():
    return {"message": "API Running"}

@app.get("/complaints")
def get_complaints():
    return df.to_dict(orient="records")

@app.get("/summary")
def get_summary():
    total = len(df)
    closed = len(df[df["Status"] == "Closed"])
    avg_time = df["Closure_Time"].mean()

    return {
        "total_complaints": total,
        "closed_complaints": closed,
        "avg_closure_time": round(avg_time, 2)
    }