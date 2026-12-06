from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    baru = Matkul(kode="IF25-30002", nama="Etika Profesi", sks=2)
    db.add(baru)
    # db.commit()  <- sengaja dihapus (dijadikan komentar)

    total = len(db.scalars(select(Matkul)).all())
    print("Di dalam session, jumlah matkul:", total)