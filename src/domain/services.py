"""
Domain services - core business logic.
"""
from typing import Dict, Any
from .entities import SampleEntity, ProcessingResult


class SampleService:
    """Sample business service for demonstration."""
    
    def __init__(self):
        """Initialize the service."""
        self._processing_count = 0
    
    def process(self, entity: SampleEntity) -> ProcessingResult:
        """
        Process a sample entity.
        
        Args:
            entity: The entity to process
            
        Returns:
            ProcessingResult with the result of processing
        """
        try:
            # Simulate business logic
            self._processing_count += 1
            
            # Validate entity
            if not entity.name or entity.value <= 0:
                return ProcessingResult(
                    success=False,
                    message="Invalid entity data",
                    error="Name must be provided and value must be positive"
                )
            
            # Process the entity
            processed_data = self._apply_business_rules(entity)
            
            return ProcessingResult(
                success=True,
                message=f"Successfully processed entity '{entity.name}'",
                data=processed_data
            )
            
        except Exception as e:
            return ProcessingResult(
                success=False,
                message="Processing failed",
                error=str(e)
            )
    
    def _apply_business_rules(self, entity: SampleEntity) -> Dict[str, Any]:
        """
        Apply business rules to the entity.
        
        Args:
            entity: The entity to process
            
        Returns:
            Dictionary with processed data
        """
        # Example business rules
        processed_value = entity.value * 2 if entity.value > 50 else entity.value + 10
        
        return {
            "original_value": entity.value,
            "processed_value": processed_value,
            "processing_count": self._processing_count,
            "metadata": entity.metadata,
            "business_rule_applied": entity.value > 50
        }
    
    def get_processing_stats(self) -> Dict[str, Any]:
        """
        Get processing statistics.
        
        Returns:
            Dictionary with processing statistics
        """
        return {
            "total_processed": self._processing_count,
            "service_name": self.__class__.__name__
        }
