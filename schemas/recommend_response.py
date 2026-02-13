from pydantic import BaseModel,Field
from typing import List,Dict


class RecommendResponse(BaseModel):
    recommendations: List[Dict[str, str]] = Field(
        ...,
        description="A list of recommended movies with their titles and posters paths")