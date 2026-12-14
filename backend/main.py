from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator
from typing import List, Dict, Any

app = FastAPI(title="Test API")

#Тестовая DB

USERS_LIST = {
    "user1": {"password": "pass123", "balance": 1000},
    "user2": {"password": "qwerty", "balance": 50}
}

PLAYERS_LIST = [
    {"id": 1, "name": "player1", "level": 1},
    {"id": 2, "name": "player2", "level": 11},
    {"id": 3, "name": "player3", "level": 111}
]

ITEMS_LIST = {
    "sword": {"name": "Меч", "price": 500},
    "potion": {"name": "Зелье", "price": 50},
    "shield": {"name": "Щит", "price": 300}
}


#Модели

class LoginRequest(BaseModel):
    username: str
    password: str

    @field_validator("username")
    @classmethod
    def username_not_empty(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError("Имя пользователя не может быть пустым")
        return v.strip()


class LoginResponse(BaseModel):
    success: bool
    username: str
    message: str


class PurchaseRequest(BaseModel):
    username: str
    item: str


class PurchaseResponse(BaseModel):
    success: bool
    item: str
    remaining_balance: int
    message: str


#API endpoints

@app.get("/status")
def health() -> Dict[str, str]:
    """Проверка работоспособности сервера"""
    return {"status": "ok"}


@app.post("/login", response_model=LoginResponse)
def login(request: LoginRequest) -> LoginResponse:
    """
    Проверка логина.
    Возвращает success=true при верных данных, false при неверных.
    """
    user = USERS_LIST.get(request.username)

    if not user or user["password"] != request.password:
        return LoginResponse(
            success=False,
            username=request.username,
            message="Неверное имя пользователя или пароль"
        )

    return LoginResponse(
        success=True,
        username=request.username,
        message="Успешная авторизация"
    )


@app.get("/players", response_model=List[dict])
def get_players() -> List[Dict[str, Any]]:
    """Получить список всех игроков (без авторизации)"""
    return PLAYERS_LIST


@app.get("/balance/{username}")
def get_balance(username: str) -> Dict[str, Any]:
    """Получить баланс игрока по имени"""
    user = USERS_LIST.get(username)
    if not user:
        raise HTTPException(status_code=404, detail="Пользователь не найден")
    
    return {"username": username, "balance": user["balance"]}


@app.post("/purchase", response_model=PurchaseResponse)
def purchase(request: PurchaseRequest) -> PurchaseResponse:
    """
    Совершить покупку.
    - 404, если товара нет
    - 402, если недостаточно средств
    - 200 при успехе
    """
    user = USERS_LIST.get(request.username)
    if not user:
        raise HTTPException(status_code=404, detail="Пользователь не найден")

    item = ITEMS_LIST.get(request.item)
    if not item:
        raise HTTPException(status_code=404, detail=f"Предмет '{request.item}' не найден")

    if user["balance"] < item["price"]:
        raise HTTPException(
            status_code=402,
            detail=f"Недостаточно средств. Необходимо {item['price']}, в наличии {user['balance']}"
        )

    # Списываем деньги
    user["balance"] -= item["price"]

    return PurchaseResponse(
        success=True,
        item=item["name"],
        remaining_balance=user["balance"],
        message=f"Приобретено {item['name']} за {item['price']}"
    )