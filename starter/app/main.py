from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Matkul

app = FastAPI(title="API KRS dengan PostgreSQL")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"], allow_methods=["*"], allow_headers=["*"])

DB = Annotated[Session, Depends(get_db)]


class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")
    nama: str = Field(min_length=3, max_length=100)
    sks: int = Field(ge=1, le=6)


class MatkulOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    kode: str
    nama: str
    sks: int


@app.get("/matkul", response_model=list[MatkulOut])
def daftar(db: DB, sks: int | None = None, batas: int = 12):
    stmt = select(Matkul).order_by(Matkul.nama).limit(batas)
    if sks is not None:
        stmt = stmt.where(Matkul.sks == sks)
    return db.scalars(stmt).all()


@app.post("/matkul", status_code=201, response_model=MatkulOut)
def tambah(data: MatkulIn, db: DB):
    ada = db.scalar(select(Matkul).where(Matkul.kode == data.kode))
    if ada is not None:
        raise HTTPException(status_code=409, detail="Kode matkul sudah ada")
    baru = Matkul(**data.model_dump())
    db.add(baru)
    db.commit()
    db.refresh(baru)
    return baru