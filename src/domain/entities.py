"""
Domain entities - core business objects.
"""
from dataclasses import dataclass
from typing import Any, Dict, Optional
from pydantic import BaseModel, Field


class SampleEntity(BaseModel):
    """Sample business entity for demonstration."""
    
    name: str = Field(..., description="Entity name")
    value: int = Field(..., description="Entity value")
    metadata: Optional[Dict[str, Any]] = Field(default_factory=dict, description="Additional metadata")
    
    class Config:
        """Pydantic configuration."""
        validate_assignment = True
        extra = "forbid"
    
    def __str__(self) -> str:
        """String representation of the entity."""
        return f"SampleEntity(name='{self.name}', value={self.value})"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert entity to dictionary."""
        return self.model_dump()


@dataclass
class ProcessingResult:
    """Result of processing an entity."""
    
    success: bool
    message: str
    data: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    
    def __str__(self) -> str:
        """String representation of the result."""
        status = "SUCCESS" if self.success else "FAILED"
        return f"ProcessingResult({status}: {self.message})"
