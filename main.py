from fastapi import FastAPI
from pydantic import BaseModel

from termination_logic import evaluate_termination

app = FastAPI()


class ScoreRequest(BaseModel):
    scores: list[float]


@app.post("/early-termination")
def early_termination(data: ScoreRequest):

    result = evaluate_termination(data.scores)

    return result