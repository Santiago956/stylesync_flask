from pydantic import BaseModel

class LoginPayload(BaseModel):
    """
    Represents the payload for the login request.
    """
    username: str
    password: str    