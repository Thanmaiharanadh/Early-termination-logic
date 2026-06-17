# Early Termination Logic

## Overview

Early Termination Logic is a rule-based decision module designed for automated interview systems. It evaluates a candidate's performance using historical interview scores and determines whether the interview should continue or terminate early.

The module helps optimize interview workflows by reducing unnecessary interview duration for consistently low-performing candidates while ensuring that isolated poor responses do not result in premature termination.

---

## Key Features

* Rule-based interview termination decisions
* Minimum question threshold enforcement
* Consistent low-performance detection
* Average performance evaluation
* FastAPI-based REST API
* Simulation and validation test cases
* Modular and extensible architecture

---

## Decision Strategy

The system evaluates candidate performance using the following rules:

### Minimum Question Threshold

Termination decisions are not considered until a minimum number of questions have been answered. This prevents decisions from being made using insufficient data.

### Consistent Low Performance Detection

Recent performance is analyzed to identify continuous low-scoring responses. Interviews may be terminated when poor performance is observed across multiple consecutive questions.

### Average Performance Evaluation

Overall candidate performance is evaluated using the average score across all completed questions. Consistently low average performance may trigger interview termination.

### Protection Against Premature Termination

A single poor response should not result in interview termination. The system focuses on performance trends rather than isolated events.

---

## API Specification

### Endpoint

```http
POST /early-termination
```

### Request Payload

```json
{
  "scores": [2, 3, 2, 1, 2]
}
```

### Response Payload

```json
{
  "terminate": true,
  "reason": "consistently low scores"
}
```

---

## Running the Application

### Install Dependencies

```bash
pip install fastapi uvicorn
```

### Start the API Server

```bash
python -m uvicorn main:app --reload
```

### Access Interactive API Documentation

```text
http://127.0.0.1:8000/docs
```

---

## Test Scenarios

The implementation has been validated against multiple interview performance patterns, including:

* High-performing candidates
* Consistently low-performing candidates
* Single poor-answer scenarios
* Borderline performance cases
* Minimum threshold conditions

Run simulation tests using:

```bash
python test_cases.py
```

---

## Project Structure

```text
early_termination_logic/
│
├── main.py
├── termination_logic.py
├── test_cases.py
├── README.md
└── .venv/
```

---

## Technology Stack

* Python
* FastAPI
* Uvicorn

---

## Future Enhancements

* Dynamic threshold adjustment
* Performance trend analysis
* Confidence-based termination scoring
* Integration with interview orchestration systems
* Configurable evaluation policies
