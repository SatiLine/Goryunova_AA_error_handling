from fastapi import APIRouter

test_router = APIRouter(prefix="/test", tags=["Test"])

@test_router.get("/")
async def test():
    return {"message": "Test endpoint works"}