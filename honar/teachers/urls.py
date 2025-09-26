from rest_framework.routers import DefaultRouter
from .views import TecherViewset

router = DefaultRouter()
router.register(r'teacher', TecherViewset)

urlpatterns = router.urls