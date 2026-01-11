from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from jose import jwt
from database import SessionLocal, engine
from models import Base, User, Task
from auth import hash_password, verify_password, create_token, SECRET_KEY, ALGORITHM

Base.metadata.create_all(bind=engine)

app = FastAPI(debug=True)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_user(token: str, db: Session):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return db.get(User, payload["id"])
    except:
        raise HTTPException(401)


from sqlalchemy.exc import IntegrityError

@app.post("/register")
def register(email: str, password: str, db: Session = Depends(get_db)):
    user = User(email=email, password=hash_password(password))
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="User already exists")
    return {"msg": "ok"}


@app.post("/login")
def login(email: str, password: str, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email==email).first()
    if not user or not verify_password(password, user.password):
        raise HTTPException(401)
    return {"token": create_token({"id": user.id})}

@app.post("/tasks")
def add(title: str, token: str, db: Session = Depends(get_db)):
    user = get_user(token, db)
    task = Task(title=title, user_id=user.id)
    db.add(task)
    db.commit()
    return {"msg": "added"}

@app.get("/tasks")
def get_tasks(token: str, db: Session = Depends(get_db)):
    user = get_user(token, db)
    return db.query(Task).filter(Task.user_id==user.id).all()

from fastapi.responses import HTMLResponse

@app.get("/")
def home():
    return HTMLResponse(open("frontend.html", encoding="utf-8").read())


