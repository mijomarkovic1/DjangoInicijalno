from django.http import JsonResponse
from django.contrib.auth.models import User
import time

def create_test_user(request):

   user = User.objects.create(
       first_name = "Mijo",
       last_name = "Marković",
       username=f"test{int(time.time())}",
   )
   return JsonResponse({
       "id": user.id,
       "username": user.username,
       "first_name": user.first_name,
       "last_name": user.last_name,
   })

# Create your views here.
def index(request):
    return JsonResponse("Pozdrav svijetu od Djanga!")