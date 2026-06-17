from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello FastAPI"}

@app.get("/memo")
def memo_list():
    # sql実行
    return {
        "items": [
            {
                "title": "hoge",
                "content": "fuga",
            }
            # ...
        ]
    }