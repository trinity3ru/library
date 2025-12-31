from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession

from fastapi import HTTPException

from models.books import BooksModel

from schemas.books import SBook, SBookAdd

class BookRepository:
    @classmethod
    async def add_book(cls, session: AsyncSession, data: SBookAdd)->SBook:
        book_dict = data.model_dump()
        book = BooksModel(**book_dict)
        session.add(book)
        await session.commit()
        await session.refresh(book)
        return book
    

    @classmethod
    async def get_books(cls, session: AsyncSession):
        query = select(BooksModel)
         
        result = await session.execute(query)
        return result.scalars().all()
    
    @classmethod
    async def get_book(cls, session: AsyncSession, data: int):
        query = select(BooksModel).where(BooksModel.id == data)
        
        result = await session.execute(query)
        book = result.scalar_one_or_none()
        if not book:
            return None
        return book
    
    

    @classmethod
    async def update_book(cls, session: AsyncSession, data:int, book: SBookAdd):
        book_dict = book.model_dump()
        query = select(BooksModel).where(BooksModel.id == data)
        result = await session.execute(query)
        existing_book = result.scalar_one_or_none()
        if not existing_book:
            return None 
        query = (
            update(BooksModel)
            .where(BooksModel.id == data)
            .values(**book_dict)
            .returning(BooksModel)
        )
        result = await session.execute(query)
        await session.commit()
        updated_book = result.scalar_one_or_none()
         
        return updated_book
      
         

    @classmethod
    async def delete_book(cls, session: AsyncSession, data: int):
        query = select(BooksModel).where(BooksModel.id == data)
        result = await session.execute(query)
        book = result.scalar_one_or_none()
        if not book:
            return False
        query = delete(BooksModel).where(BooksModel.id == data)
        result = await session.execute(query)
        await session.commit()
        return True
        
