#!/usr/bin/env python
"""
Test if the syntax fix worked
"""

import sys
import os

# Add the Django project to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'ammachi_django_backend'))

try:
    # Try to import the recommendation service
    from api.recommendation_service import IntelligentRecommendationService
    print("✅ Syntax fix successful! The recommendation service can be imported.")
    
    # Try to create an instance
    service = IntelligentRecommendationService()
    print("✅ Service instance created successfully!")
    
    print("\n🎉 The syntax error has been fixed!")
    print("Now you can:")
    print("1. Start the Django server: cd ammachi_django_backend && python manage.py runserver")
    print("2. Start the frontend: cd frontend && npm run dev")
    print("3. Test the recommendations in the browser")
    
except SyntaxError as e:
    print(f"❌ Syntax error still exists: {e}")
except ImportError as e:
    print(f"❌ Import error: {e}")
except Exception as e:
    print(f"❌ Other error: {e}")




