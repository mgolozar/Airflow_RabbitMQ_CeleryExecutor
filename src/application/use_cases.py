"""
Application use cases - orchestration of business logic.
"""
import time
from typing import Dict, Any
from ..domain.entities import SampleEntity
from ..domain.services import SampleService
from ..infrastructure.logging_config import get_logger

logger = get_logger(__name__)


def run_sample_job(payload: Dict[str, Any]) -> None:
    """
    Main use case for running a sample job.
    
    This function demonstrates the clean architecture pattern:
    - Takes input from external layer (Airflow)
    - Orchestrates domain services
    - Uses infrastructure for logging
    - Returns results
    
    Args:
        payload: Dictionary containing job parameters
                 Expected keys: 'name' (str), 'value' (int), 'metadata' (optional dict)
    """
    try:
        logger.info("Starting sample job with payload: %s", payload)
        
        # Create domain entity from input
        entity = SampleEntity(**payload)
        logger.info("Created entity: %s", entity)
        
        # Use domain service for business logic
        service = SampleService()
        logger.info("Processing entity with service...")
        
        # Execute business logic
        result = service.process(entity)
        
        if result.success:
            logger.info("Job completed successfully: %s", result.message)
            logger.info("Processing result: %s", result.data)
        else:
            logger.error("Job failed: %s", result.error)
            raise RuntimeError(f"Job processing failed: {result.error}")
        
        # Simulate some processing time
        logger.info("Simulating processing time...")
        time.sleep(3)
        
        # Log final statistics
        stats = service.get_processing_stats()
        logger.info("Job finished. Service stats: %s", stats)
        
    except Exception as e:
        logger.error("Unexpected error in sample job: %s", str(e), exc_info=True)
        raise


def run_batch_job(payloads: list[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Batch processing use case for multiple entities.
    
    Args:
        payloads: List of payload dictionaries
        
    Returns:
        Dictionary with batch processing results
    """
    logger.info("Starting batch job with %d entities", len(payloads))
    
    results = []
    service = SampleService()
    
    for i, payload in enumerate(payloads):
        try:
            logger.info("Processing entity %d/%d", i + 1, len(payloads))
            entity = SampleEntity(**payload)
            result = service.process(entity)
            results.append({
                "index": i,
                "entity_name": entity.name,
                "success": result.success,
                "message": result.message,
                "data": result.data
            })
        except Exception as e:
            logger.error("Failed to process entity %d: %s", i, str(e))
            results.append({
                "index": i,
                "entity_name": payload.get("name", "unknown"),
                "success": False,
                "message": "Processing failed",
                "error": str(e)
            })
    
    batch_stats = service.get_processing_stats()
    
    return {
        "total_entities": len(payloads),
        "successful": sum(1 for r in results if r["success"]),
        "failed": sum(1 for r in results if not r["success"]),
        "results": results,
        "batch_stats": batch_stats
    }
