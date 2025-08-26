#!/usr/bin/env python3
"""
Simple test script to verify business logic works independently.

This script demonstrates that the business logic in src/ can be tested
and run without Airflow, following clean architecture principles.
"""

import sys
from pathlib import Path

# Add src to path
src_dir = Path(__file__).parent / "src"
sys.path.insert(0, str(src_dir))

from application.use_cases import run_sample_job, run_batch_job
from domain.entities import SampleEntity
from domain.services import SampleService


def test_single_entity():
    """Test single entity processing."""
    print("=== Testing Single Entity Processing ===")
    
    # Test with valid data
    payload = {
        "name": "test_entity",
        "value": 42,
        "metadata": {"test": True}
    }
    
    try:
        run_sample_job(payload)
        print("✅ Single entity processing successful")
    except Exception as e:
        print(f"❌ Single entity processing failed: {e}")


def test_batch_processing():
    """Test batch processing."""
    print("\n=== Testing Batch Processing ===")
    
    payloads = [
        {"name": "batch_1", "value": 10, "metadata": {"batch": 1}},
        {"name": "batch_2", "value": 75, "metadata": {"batch": 1}},
        {"name": "batch_3", "value": 30, "metadata": {"batch": 1}},
    ]
    
    try:
        result = run_batch_job(payloads)
        print(f"✅ Batch processing successful: {result['successful']}/{result['total_entities']} entities processed")
        print(f"   Results: {result['results']}")
    except Exception as e:
        print(f"❌ Batch processing failed: {e}")


def test_domain_entities():
    """Test domain entities directly."""
    print("\n=== Testing Domain Entities ===")
    
    try:
        # Create entity
        entity = SampleEntity(name="direct_test", value=100)
        print(f"✅ Entity created: {entity}")
        
        # Test service directly
        service = SampleService()
        result = service.process(entity)
        print(f"✅ Service processing: {result}")
        
        # Test validation
        try:
            invalid_entity = SampleEntity(name="", value=-1)
            print("❌ Invalid entity should have failed validation")
        except Exception:
            print("✅ Invalid entity validation working correctly")
            
    except Exception as e:
        print(f"❌ Domain entity test failed: {e}")


def main():
    """Run all tests."""
    print("🧪 Testing Clean Architecture Business Logic\n")
    
    test_domain_entities()
    test_single_entity()
    test_batch_processing()
    
    print("\n🎉 All tests completed!")


if __name__ == "__main__":
    main()
