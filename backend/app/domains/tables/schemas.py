from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel


class TableBase(BaseModel):
    table_number: str
    capacity: int = 4
    min_capacity: int = 1
    shape: str = "RECTANGLE"
    position_x: float = 0.0
    position_y: float = 0.0
    status: str = "AVAILABLE"
    is_active: bool = True


class TableCreate(TableBase):
    section_id: str
    branch_id: str


class TableUpdateStatus(BaseModel):
    status: str  # AVAILABLE, OCCUPIED, RESERVED, CLEANING, OUT_OF_SERVICE


class TableResponse(TableBase):
    id: str
    branch_id: str
    section_id: str
    qr_code_url: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class SectionBase(BaseModel):
    name: str
    is_outdoor: bool = False
    is_smoking: bool = False
    is_active: bool = True


class SectionCreate(SectionBase):
    floor_id: str


class SectionResponse(SectionBase):
    id: str
    floor_id: str
    tables: List[TableResponse] = []
    created_at: datetime

    class Config:
        from_attributes = True


class FloorBase(BaseModel):
    name: str
    level_number: int = 1
    is_active: bool = True


class FloorCreate(FloorBase):
    branch_id: str


class FloorResponse(FloorBase):
    id: str
    branch_id: str
    sections: List[SectionResponse] = []
    created_at: datetime

    class Config:
        from_attributes = True
