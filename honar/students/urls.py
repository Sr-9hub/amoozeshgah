from rest_framework.routers import DefaultRouter
from .views import StudentViewset

router = DefaultRouter()
router.register(r"students", StudentViewset)

urlpatterns = router.urls