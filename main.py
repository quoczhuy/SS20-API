from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import models
from database import engine
from router import router

# Khởi tạo bảng
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Management API")

# Đăng ký router
app.include_router(router)

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"statusCode": 500, "message": "Lỗi hệ thống", "error": str(exc)}
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)