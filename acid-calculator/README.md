# Acid Calculator Backend

A simple Flask backend server for acid calculation applications that can calculate pH and acid/base proportions.

## Features

- Calculate pH of weak acid solutions
- Calculate acid/base proportions using the Henderson-Hasselbalch equation
- RESTful API endpoints for frontend integration
- Database of common acids with their pKa values

## Endpoints

### GET /
Returns API information and available endpoints

### POST /calculate-ph
Calculate pH of an acid solution

**Request Body:**
```json
{
  "concentration": 0.1,
  "ka": 1.8e-5
}
```

**Response:**
```json
{
  "ph": 2.87,
  "concentration": 0.1,
  "ka": 1.8e-5
}
```

### POST /calculate-proportions
Calculate acid and base concentrations based on pH

**Request Body:**
```json
{
  "concentration": 0.1,
  "ka": 1.8e-5,
  "ph": 4.75
}
```

**Response:**
```json
{
  "acid_concentration": 0.05,
  "base_concentration": 0.05,
  "ratio": 1.0,
  "concentration": 0.1,
  "ka": 1.8e-5,
  "ph": 4.75
}
```

## Common Acids and Their pKa Values

| Ácido | Tipo | pKa aproximado |
|-------|------|----------------|
| Salicílico | BHA | 2.97 |
| Cítrico | AHA | 3.13 |
| Málico | AHA | 3.40 |
| Mandélico | AHA | 3.41 |
| Glicólico | AHA | 3.83 |
| Láctico | AHA | 3.86 |
| Azelaico | Dicarboxílico | 4.55 |

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the server:
```bash
python app.py
```

The server will start on http://localhost:5000

## Usage

The backend provides two main calculation endpoints that can be called from the frontend to perform acid calculations.