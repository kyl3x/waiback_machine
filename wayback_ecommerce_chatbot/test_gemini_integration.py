#!/usr/bin/env python3
"""
Test script to verify Gemini API integration works correctly.
"""

import os
import sys
import datetime

# Add the parent directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.components.content_analyzer import ContentAnalyzer
from app.components.query_processor import QueryProcessor

def test_gemini_integration():
    """Test basic Gemini API functionality"""
    
    # Check if API key is available
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("ERROR: GEMINI_API_KEY environment variable not set")
        print("Please set your Gemini API key in the environment or .env file")
        return False
    
    print("SUCCESS: GEMINI_API_KEY found")
    
    try:
        # Test ContentAnalyzer
        print("\nTesting ContentAnalyzer...")
        analyzer = ContentAnalyzer(model_name="gemini-flash-latest")
        
        test_content = """
        PROMOTIONS:
        - 20% off all items with code SAVE20
        - Free shipping on orders over £50
        
        FEATURED PRODUCTS:
        - Winter coats - £99.99
        - Boots collection - from £49.99
        """
        
        result = analyzer.analyze_content(
            domain="test.com",
            snapshot_date=datetime.date(2023, 11, 25),  # Black Friday
            extracted_content=test_content,
            query_context="What promotions were running?"
        )
        
        print("SUCCESS: ContentAnalyzer working correctly")
        print(f"Sample analysis: {result[:100]}...")
        
    except Exception as e:
        print(f"ERROR: ContentAnalyzer failed: {e}")
        print("This might be due to content filtering or API issues.")
        return False
    
    try:
        # Test QueryProcessor
        print("\nTesting QueryProcessor...")
        processor = QueryProcessor(model_name="gemini-flash-latest")
        
        query_result = processor.process_query("What was asos.com promoting last Christmas?")
        
        print("SUCCESS: QueryProcessor working correctly")
        print(f"Extracted domain: {query_result['domain']}")
        print(f"Target date: {query_result['target_date']}")
        
    except Exception as e:
        print(f"ERROR: QueryProcessor failed: {e}")
        return False
    
    print("\nAll tests passed! Gemini integration is working correctly.")
    return True

if __name__ == "__main__":
    success = test_gemini_integration()
    sys.exit(0 if success else 1)