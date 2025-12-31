from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer, Boolean
from database import Model


class BooksModel(Model):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, init=False)
    title: Mapped[str] = mapped_column(String(255))
    author: Mapped[str] = mapped_column(String(255))
    year: Mapped[int] = mapped_column(Integer)
    pages: Mapped[int] = mapped_column(Integer)
    is_read: Mapped[bool] = mapped_column(Boolean, default=False)

    def __repr__(self):
        return f"Books(id={self.id}, title={self.title}, author={self.author}, year={self.year}, pages={self.pages}, is_read={self.is_read})"
