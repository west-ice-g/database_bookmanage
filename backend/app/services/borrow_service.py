from sqlalchemy.orm import Session
from sqlalchemy import text


def borrow_book(db: Session, reader_id: int, book_id: int):
    """借书 — 通过存储过程实现事务操作"""
    result = db.execute(
        text("CALL sp_borrow_book(:reader_id, :book_id, @out_result, @out_message)"),
        {"reader_id": reader_id, "book_id": book_id}
    )
    out = db.execute(text("SELECT @out_result AS result, @out_message AS message")).fetchone()
    db.commit()
    return {"success": bool(out.result), "message": out.message}


def return_book(db: Session, borrow_id: int):
    """还书 — 通过存储过程实现"""
    result = db.execute(
        text("CALL sp_return_book(:borrow_id, @out_result, @out_message)"),
        {"borrow_id": borrow_id}
    )
    out = db.execute(text("SELECT @out_result AS result, @out_message AS message")).fetchone()
    db.commit()
    return {"success": bool(out.result), "message": out.message}
