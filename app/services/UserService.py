from app.repositories import UserRepository

def create_user(db, user):
    # poderia validar email duplicado aqui
    return UserRepository.create(db, user)


def get_users(db):
    return UserRepository.get_all(db)


def get_user(db, user_id):
    return UserRepository.get_by_id(db, user_id)


def delete_user(db, user_id):
    return UserRepository.delete(db, user_id)