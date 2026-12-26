"""Sample users. A real system would use single sign-on; the roles are what matter here."""

from dataclasses import dataclass

from fastapi import Header, HTTPException


@dataclass(frozen=True)
class User:
    id: str
    name: str
    role: str  # program_manager | engineer | vendor


USERS = {
    "meera": User("meera", "Meera (Program Manager)", "program_manager"),
    "arun": User("arun", "Arun (Engineer)", "engineer"),
    "northline": User("northline", "Northline (Vendor)", "vendor"),
}


def current_user(x_user: str = Header(default="")) -> User:
    user = USERS.get(x_user)
    if user is None:
        raise HTTPException(status_code=401, detail="Unknown user")
    return user
