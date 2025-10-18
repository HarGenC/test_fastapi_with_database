from typing import Annotated
from sqlalchemy.orm import Mapped, mapped_column
from database.database import Base

intpk = Annotated[int, mapped_column(autoincrement=True, primary_key=True)]

class UsersOrm(Base):
    __tablename__="users"

    id:Mapped[intpk]
    email:Mapped[str] = mapped_column(unique=True)
    full_name:Mapped[str]
    hashed_password:Mapped[str]