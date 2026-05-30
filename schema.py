from pydantic import BaseModel
from typing import List, Union

class ResumeSchema(BaseModel):
    name: str
    email: str
    phone: str
    skills: List[str]
    total_experience_years: Union[int, str]