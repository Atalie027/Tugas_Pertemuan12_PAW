from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    ada = db.scalar(select(Matkul).where(Matkul.kode == "IF25-30001"))
    if ada is None:
        baru = Matkul(kode="IF25-30001", nama="Kecerdasan Buatan", sks=3)
        db.add(baru)
        db.commit()
        print("Ditambahkan:", baru.kode, baru.nama)
    else:
        print("Sudah ada, tidak ditambah:", ada.kode, ada.nama)

    total = len(db.scalars(select(Matkul)).all())
    print("Jumlah matkul sekarang:", total)