from sqlalchemy.orm import Session
from app.models.User import User
from app.models.Car import Car

def seed_database(db: Session):
    if db.query(User).first() is None:
        print("Criando dados fictícios...")

        u1 = User(nome="Felipe Fontana Seganfredo", email="felipe@test.com", senha="123")
        u2 = User(nome="Elder Fontana", email="elder@if.edu.br", senha="123")
        u3 = User(nome="João Silva", email="joao@test.com", senha="123")
        
        db.add_all([u1, u2, u3])
        db.commit()
        
        cars = [
            Car(marca="Chevrolet", modelo="Veraneio", owner_id=u1.id),
            Car(marca="Citroën", modelo="C4 Lounge", owner_id=u2.id),
            Car(marca="Volkswagen", modelo="Fusca", owner_id=u1.id),
            Car(marca="Toyota", modelo="Hilux", owner_id=u3.id),
            Car(marca="Fiat", modelo="Uno com Escada", owner_id=u2.id),
            Car(marca="Ford", modelo="Maverick", owner_id=u1.id)
        ]
        
        db.add_all(cars)
        db.commit()
        print("Banco de dados mockado com sucesso")