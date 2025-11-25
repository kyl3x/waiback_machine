#!/usr/bin/env python3
"""
Comprehensive test script to verify all new Gemini models work correctly.
"""

import os
import sys
import datetime

# Add the parent directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.components.content_analyzer import ContentAnalyzer
from app.components.query_processor import QueryProcessor

def test_model(model_name):
    """Test a specific Gemini model"""
    print(f"\n{'='*60}")
    print(f"TESTING MODEL: {model_name}")
    print(f"{'='*60}")
    
    try:
        # Test ContentAnalyzer
        print(f"\n1. Testing ContentAnalyzer with {model_name}...")
        analyzer = ContentAnalyzer(model_name=model_name)
        
        test_content = """
        BLACK FRIDAY DEALS:
        - 50% off all winter coats
        - Buy 2 get 1 free on skincare
        - Free delivery on orders over £30
        
        FEATURED PRODUCTS:
        - Designer handbags - from £199
        - Winter boots - £89.99
        """
        
        result = analyzer.analyze_content(
            domain="testsite.com",
            snapshot_date=datetime.date(2023, 11, 24),  # Black Friday 2023
            extracted_content=test_content,
            query_context="What Black Friday promotions were running?"
        )
        
        print(f"SUCCESS: ContentAnalyzer working with {model_name}")
        print(f"   Sample output: {result[:150]}...")
        
    except Exception as e:
        print(f"ERROR: ContentAnalyzer FAILED with {model_name}: {e}")
        return False
    
    try:
        # Test QueryProcessor
        print(f"\n2. Testing QueryProcessor with {model_name}...")
        processor = QueryProcessor(model_name=model_name)
        
        query_result = processor.process_query("What was amazon.com promoting last Christmas?")
        
        print(f"SUCCESS: QueryProcessor working with {model_name}")
        print(f"   Extracted domain: {query_result['domain']}")
        print(f"   Target date: {query_result['target_date']}")
        print(f"   Focus: {query_result['focus']}")
        
    except Exception as e:
        print(f"ERROR: QueryProcessor FAILED with {model_name}: {e}")
        return False
    
    print(f"\nSUCCESS: ALL TESTS PASSED for {model_name}")
    return True

def main():
    """Test all new Gemini models"""
    
    # Check if API key is available
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("ERROR: GEMINI_API_KEY environment variable not set")
        print("Please set your Gemini API key in the environment or .env file")
        return False
    
    print("SUCCESS: GEMINI_API_KEY found")
    
    # List of new models to test
    models_to_test = [
        "gemini-flash-latest",
        "gemini-flash-lite-latest", 
        "gemini-3-pro-preview"
    ]
    
    results = {}
    
    for model in models_to_test:
        success = test_model(model)
        results[model] = success
    
    # Summary
    print(f"\n{'='*60}")
    print("FINAL RESULTS SUMMARY")
    print(f"{'='*60}")
    
    all_passed = True
    for model, success in results.items():
        status = "PASS" if success else "FAIL"
        print(f"{model:<25} {status}")
        if not success:
            all_passed = False
    
    print(f"\n{'='*60}")
    if all_passed:
        print("SUCCESS: ALL MODELS WORKING CORRECTLY!")
        print("The new Gemini model configuration is fully functional.")
    else:
        print("WARNING: SOME MODELS FAILED!")
        print("Please check the error messages above for details.")
    print(f"{'='*60}")
    
    return all_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)