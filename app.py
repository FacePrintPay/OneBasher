from fastapi import FastAPI
app=FastAPI(title='OneBasher')
@app.get('/api/health')
def h(): return {'status':'ok','node':'OneBasher'}
