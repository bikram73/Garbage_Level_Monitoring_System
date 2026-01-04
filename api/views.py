from django.shortcuts import redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from datetime import datetime

# Create your views here.
from .models import Readings


@csrf_exempt
def add_entry(request, id, level):
    """API endpoint to receive sensor data"""
    try:
        # Validate input
        dustbin_id = int(id)
        level_value = int(level)
        
        if not (0 <= level_value <= 100):
            return JsonResponse({
                'error': 'Level must be between 0 and 100',
                'status': 'failed'
            }, status=400)
        
        # Save the reading
        api_add = Readings(dustbin_id=dustbin_id, level=level_value)
        api_add.save()
        
        return JsonResponse({
            'message': f'Data saved successfully for dustbin {dustbin_id}',
            'dustbin_id': dustbin_id,
            'level': level_value,
            'timestamp': datetime.now().isoformat(),
            'status': 'success'
        })
        
    except ValueError:
        return JsonResponse({
            'error': 'Invalid dustbin ID or level value',
            'status': 'failed'
        }, status=400)
    except Exception as e:
        return JsonResponse({
            'error': str(e),
            'status': 'failed'
        }, status=500)
