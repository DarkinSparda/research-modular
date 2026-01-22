from ninja import Schema
from datetime import datetime
from typing import Optional


class RegisterIn(Schema):
    email: str
    password: str
    name: str


class LoginIn(Schema):
    email: str
    password: str


class UserOut(Schema):
    id: int
    email: str
    name: str


class AuthResponse(Schema):
    user: UserOut
    token: str
