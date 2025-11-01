# Minimal FastAPI backend for Project Samarth prototype (uses sample_data.sqlite)
from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3
import uvicorn
import json

app = FastAPI()

DB = 'sample_data.sqlite'

class AskReq(BaseModel):
    question: str

def query_avg_rain(states, start_year=None, end_year=None):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    placeholders = ','.join('?' for _ in states)
    params = states.copy()
    q = f"""SELECT state, AVG(total_mm) as avg_mm, MIN(year) as min_year, MAX(year) as max_year, source_title, source_url
           FROM rainfall WHERE state IN ({placeholders})
           GROUP BY state"""
    c.execute(q, params)
    rows = c.fetchall()
    conn.close()
    return rows

def top_crops(states, top_n=3):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    placeholders = ','.join('?' for _ in states)
    q = f"""SELECT state, crop, SUM(production_tonnes) as total_prod, source_title, source_url
           FROM crop_production WHERE state IN ({placeholders})
           GROUP BY state, crop ORDER BY state, total_prod DESC"""
    c.execute(q, states)
    rows = c.fetchall()
    conn.close()
    # Group by state and pick top_n per state
    result = {}
    for state, crop, total, title, url in rows:
        result.setdefault(state, []).append({'crop':crop, 'production_tonnes': total, 'source_title': title, 'source_url': url})
    for s in result:
        result[s] = result[s][:top_n]
    return result

@app.post('/ask')
def ask(req: AskReq):
    q = req.question.lower()
    # Very naive parsing for demo purposes
    if 'compare' in q and 'rainfall' in q:
        # extract states by looking for 'in state' pattern or two state names (mock). For demo, we'll assume Maharashtra and Karnataka
        states = ['Maharashtra','Karnataka']
        rain_rows = query_avg_rain(states)
        crops = top_crops(states, top_n=3)
        # build answer
        ans_lines = []
        citations = []
        for row in rain_rows:
            state, avg_mm, min_y, max_y, s_title, s_url = row
            ans_lines.append(f"Average annual rainfall for {state}: {avg_mm:.1f} mm (data {min_y}-{max_y})")
            citations.append({'title': s_title, 'url': s_url})
        ans_lines.append('\nTop crops by production (aggregate):')
        for s, items in crops.items():
            ans_lines.append(f"\n{s}:")
            for it in items:
                ans_lines.append(f"- {it['crop']} — {int(it['production_tonnes']):,} tonnes")
                citations.append({'title': it['source_title'], 'url': it['source_url']})
        return {'answer': '\n'.join(ans_lines), 'citations': citations}
    # fallback demo
    return {'answer': "I couldn't classify the question in the demo. Try: 'Compare average annual rainfall...'", 'citations': []}

if __name__ == '__main__':
    print('Starting backend on http://0.0.0.0:8000 (use Ctrl-C to stop)')
    uvicorn.run(app, host='0.0.0.0', port=8000)
