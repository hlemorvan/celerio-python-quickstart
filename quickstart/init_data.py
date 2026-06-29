"""
Load sample data into the SQLite database.
Same dataset as celerio-angular-quickstart/quickstart-conf/01-create.sql.
"""
from app.database import SessionLocal, create_tables
from app.models.user import User
from app.models.role import Role
from app.models.author import Author
from app.models.book import Book
from app.models.project import Project
from app.models.passport import Passport


def load():
    create_tables()
    db = SessionLocal()
    try:
        if db.query(User).count() > 0:
            return  # already loaded

        # Users
        admin = User(id=-1, login="admin", password="admin", email="admin@example.com", isEnabled=True, version=1)
        user = User(id=-2, login="user", password="user", email="user@example.com", isEnabled=True, version=1)
        db.add_all([admin, user])

        # Roles
        role_admin = Role(id=-1, roleName="ROLE_ADMIN")
        role_user = Role(id=-2, roleName="ROLE_USER")
        role_monitoring = Role(id=-3, roleName="ROLE_MONITORING")
        db.add_all([role_admin, role_user, role_monitoring])

        # Authors
        authors = [
            Author(id=-1,  firstName="John01", lastName="Doe01"),
            Author(id=-2,  firstName="John02", lastName="Doe02"),
            Author(id=-3,  firstName="John03", lastName="Doe03"),
            Author(id=-4,  firstName="John04", lastName="Doe04"),
            Author(id=-5,  firstName="John05", lastName="Doe05"),
            Author(id=-6,  firstName="John06", lastName="Doe06"),
            Author(id=-7,  firstName="John07", lastName="Doe07"),
            Author(id=-8,  firstName="John08", lastName="Doe08"),
            Author(id=-9,  firstName="John09", lastName="Doe09"),
            Author(id=-10, firstName="John10", lastName="Doe10"),
            Author(id=-11, firstName="John11", lastName="Doe11"),
            Author(id=-12, firstName="John12", lastName="Doe12"),
            Author(id=-13, firstName="John13", lastName="Doe13"),
            Author(id=-14, firstName="John14", lastName="Doe14"),
            Author(id=-15, firstName="John15", lastName="Doe15"),
            Author(id=-16, firstName="John16", lastName="Doe16"),
            Author(id=-17, firstName="John17", lastName="Doe17"),
            Author(id=-18, firstName="John18", lastName="Doe18"),
            Author(id=-19, firstName="John19", lastName="Doe19"),
            Author(id=-20, firstName="John20", lastName="Doe20"),
            Author(id=-21, firstName="John21", lastName="Doe21"),
            Author(id=-22, firstName="John22", lastName="Doe22"),
            Author(id=-23, firstName="Alice",   lastName="Bee"),
            Author(id=-24, firstName="Bob",     lastName="Sponge"),
            Author(id=-25, firstName="Mick",    lastName="Jagger"),
            Author(id=-26, firstName="Charlie", lastName="Watts"),
            Author(id=-27, firstName="Bob",     lastName="Dylan"),
            Author(id=-28, firstName="Jim",     lastName="Morrison"),
        ]
        db.add_all(authors)
        db.flush()

        # Books
        books = [
            Book(id=-1,  title="Learn Angular",  summary="Angular for beginners",  authorId=-1, bestSeller=False, price=12.34),
            Book(id=-2,  title="Learn Angular2", summary="Angular2 for beginners", authorId=-1, bestSeller=True,  price=32.00),
            Book(id=-3,  title="Book 3",  summary="The Book 3",  authorId=-1, bestSeller=True,  price=11.00),
            Book(id=-4,  title="Book 4",  summary="The Book 4",  authorId=-1, bestSeller=True,  price=4.00),
            Book(id=-5,  title="Book 5",  summary="The Book 5",  authorId=-1, bestSeller=True,  price=3.50),
            Book(id=-6,  title="Book 6",  summary="The Book 6",  authorId=-1, bestSeller=True,  price=36.30),
            Book(id=-7,  title="Book 7",  summary="The Book 7",  authorId=-1, bestSeller=True,  price=30.00),
            Book(id=-8,  title="Book 8",  summary="The Book 8",  authorId=-1, bestSeller=True,  price=27.72),
            Book(id=-9,  title="Book 9",  summary="The Book 9",  authorId=-1, bestSeller=True,  price=39.00),
            Book(id=-10, title="Book 10", summary="The Book 10", authorId=-1, bestSeller=True,  price=14.00),
            Book(id=-11, title="Book 11", summary="The Book 11", authorId=-1, bestSeller=True,  price=35.00),
            Book(id=-12, title="Book 12", summary="The Book 12", authorId=-1, bestSeller=True,  price=90.00),
            Book(id=-13, title="Book 13", summary="The Book 13", authorId=-2, bestSeller=True,  price=120.00),
            Book(id=-14, title="Book 14", summary="The Book 14", authorId=-2, bestSeller=True,  price=99.00),
        ]
        db.add_all(books)

        # Project
        db.add(Project(id=-1, name="PrimeNG", url="http://www.primefaces.org/primeng/", authorId=-1, openSource=True))

        db.commit()
        print("Sample data loaded.")
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()


if __name__ == "__main__":
    load()
