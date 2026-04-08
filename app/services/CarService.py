from app.repositories import CarRepository

def create_car(db, car):
    return CarRepository.create(db, car)


def get_cars(db):
    return CarRepository.get_all(db)


def get_car(db, car_id):
    return CarRepository.get_by_id(db, car_id)


def delete_car(db, car_id):
    return CarRepository.delete(db, car_id)

def update_car(db, car_id, car_data, owner_id):
    return CarRepository.update(db, car_id, car_data.model_dump(), owner_id)