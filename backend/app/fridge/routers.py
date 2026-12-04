from fastapi import APIRouter, status
from schemas.user import UserCreate, UserResponse
from services import user_service


#Routers handle the HTTP layer—URLs, HTTP methods (GET, POST, DELETE), status codes, and incoming requests.
# Instead of putting all your routes in one giant main.py file, FastAPI's APIRouter lets you group related endpoints
# together (e.g., all /users routes in one file, all /items routes in another).

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user_data: UserCreate):
    # The router hands the work off to the service
    return user_service.register_new_user(user_data)

