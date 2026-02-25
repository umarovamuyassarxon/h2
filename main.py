from fastapi import FastAPI, HTTPException
import uvicorn

app = FastAPI()


@app.get("/")
def hello() -> dict:
    return {'message': "Hello world"}

books = [
    {'id': 1, 'name': 'Ufq', 'author': 'Said Ahmad', 'price': 70000},
    {'id': 2, 'name': "O'tkan kunlar", 'author': 'Abdulla Qodiriy', 'price': 80000},
    {'id': 3, 'name': 'Sariq devni minib', 'author': "Hudoyberdi To'xtaboyev", 'price': 75000},
    {'id': 4, 'name': 'Kecha va Kunduz', 'author': "Cho'lpon", 'price': 95000},
    {'id': 5, 'name': 'Kecha va Kunduz2', 'author': "Cho'lpon", 'price': 90000},
]

students = [
    {'id': 1, 'name':'Toxir', 'lastname': 'Toxirov', 'birth_year': 2001, 'email':'toxirtoxirov01@gmail.com'},
    {'id': 2, 'name':'Sobir', 'lastname': 'Sobirov', 'birth_year': 2002, 'email':'sobirsobirov02@gmail.com'},
    {'id': 3, 'name':'Zahro', 'lastname': 'Yosinjonova', 'birth_year': 2010, 'email':'yosinjonova10@gmail.com'},
    {'id': 4, 'name':'Abdulloh', 'lastname': 'Abdullajonov', 'birth_year':2008, 'email':'abdullajonov08@gmail.com'},
    {'id': 5, 'name':'Muyassar', 'lastname': 'Umarova', 'birth_year': 2008, 'email':'umarova08@gmail.com'},
]



doctors = [
{'id': 1, 'name': 'Anvarjon', 'age': 30, 'specialty': 'Cardiologist', 'salary': 10000},
{'id': 2, 'name': 'Oybek', 'age': 35, 'specialty': 'Pediatrician', 'salary': 8500},
{'id': 3, 'name': 'Murodjon', 'age': 52, 'specialty': 'Surgeon', 'salary': 15000},
{'id': 4, 'name': 'Akbarjon', 'age': 36, 'specialty': 'Generalist', 'salary': 9000},
{'id': 5, 'name': 'Sardor', 'age': 30, 'specialty': 'Neurologistt', 'salary': 12000},
]




teachers = [
{'id': 1, 'name': 'Muhayyoxon', 'age': 30, 'subject': 'Fizika', 'salary': 6000, 'address': 'Tinchlik 179'},
{'id': 2, 'name': 'Oybek', 'age': 35, 'subject': 'Matematika', 'salary': 8000, 'address': 'Chilonzor ko\'chasi'},
{'id': 3, 'name': 'Muharramoy', 'age': 52, 'subject': 'Tarix', 'salary': 6500, 'address': 'Yunusobod 16 uy'},
{'id': 4, 'name': 'Nosirjon', 'age': 36, 'subject': 'Jismoniy', 'salary': 4500, 'address': 'Mingdonob 45 uy'},
{'id': 5, 'name': 'Dildora', 'age': 30, 'subject': 'Algebra', 'salary': 6500, 'address': 'A.Navoiy 160'},


]

@app.get("/books/")
def view_books() -> list[dict]:
    return books

@app.get("/books/{book_id}/")
def view_book_by_id(book_id: int) -> dict:
    for book in books:
        if book.get("id") == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book Not Found")


@app.get("/students/")
def view_students() -> list[dict]:
    return students

@app.get("/students/{students_email}/")
def view_students_by_email(students_email: str) -> dict:
    for student in students:
        if student.get("email") == students_email:
            return student
    raise HTTPException(status_code=404, detail="Students Not Found")


@app.get("/doctors/")
def view_doctors() -> list[dict]:
    return doctors


@app.get("/teachers/")
def view_teachers() -> list[dict]:
    return teachers

@app.get("/teachers/{teachers_address}/")
def view_teachers_by_address(teachers_address: str) -> dict:
    for teacher in teachers:
        if teacher.get("address") == teachers_address:
            return teacher
    raise HTTPException(status_code=404, detail="Teachers Not Found")

if __name__ == '__main__':
    uvicorn.run('main:app', reload=True)