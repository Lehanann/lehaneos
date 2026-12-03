from pydantic import BaseModel, Field

class CollaborativeShareMembership(BaseModel):
    share_name: str = Field(..., title="Share Name")
    group_name: str = Field(..., title="Group Name")
    username: str = Field(..., title="Username")