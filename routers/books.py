from fastapi import APIRouter, HTTPException, Query,status
from fastapi.responses import RedirectResponse
from typing import Annotated

from schemas.books import SBook, SBookAdd
from models.books import BooksModel
from database import SessionDep
from repository import BookRepository 

from sqlalchemy import select, delete

router = APIRouter(
    prefix="/books",
    tags=["books"]
)

@router.post("", response_model = SBook)
async def add_book(book:SBookAdd, session:SessionDep,status_code=status.HTTP_201_CREATED):
    book_model = await BookRepository.add_book(session, book)
    return book_model


@router.get("/{id}", response_model=SBook)
async def get_book(id:int, session:SessionDep):
    book = await BookRepository.get_book(session, id)
    if not book:
        raise HTTPException(status_code=404, detail="Книга не найдена")
    return book

 

@router.get("", response_model=list[SBook])
async def get_books(session:SessionDep, status_code = status.HTTP_200_OK):
    books = await BookRepository.get_books(session)
    return books
    

@router.put("/{id}", response_model=SBook)
async def update_book(id:int, book:SBookAdd, session:SessionDep):
    update_book = await BookRepository.update_book(session, id, book)
    if not update_book:
        raise HTTPException(status_code=404, detail="Книга не найдена")
    return update_book


@router.delete("/{id}")
async def delete_book(id:int, session:SessionDep, status_code = status.HTTP_204_NO_CONTENT):
    result = await BookRepository.delete_book(session, id)
    if not result:
        raise HTTPException(status_code=404, detail="Книга не найдена")
  