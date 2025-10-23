from pydantic import BaseModel, Field

class Victim(BaseModel):
    full_name: str | None = Field(None, description="Victim's full name")
    age: int | None = Field(None, description="Victim's age in years")
    gender: str | None = Field(None, description="As stated in the article")

class Suspect(BaseModel):
    full_name: str | None = Field(None, description="Suspect's full name")
    relation_to_victim: str | None = Field(
        None, description="Relation as stated (e.g., partner/ex-partner)"
    )

class FemicideReport(BaseModel):
    victims: list[Victim] = Field(default_factory=list, description="Explicitly named victims")
    suspects: list[Suspect] = Field(default_factory=list, description="Explicitly named suspects")
    incident_date: str | None = Field(
        None, description="Incident date (YYYY-MM-DD) if clearly stated"
    )
    location: str | None = Field(None, description="City/Province/Country as named")
    source_title: str | None = None
    source_url: str | None = None
    source_published: str | None = Field(
        None, description="Article publication date if available (YYYY-MM-DD)"
    )
    notes: str | None = Field(
        None, description="Ambiguities or caveats explicitly mentioned"
    )
    confidence: float | None = Field(
        None, description="Overall confidence 0.0–1.0 in extracted fields"
    )
