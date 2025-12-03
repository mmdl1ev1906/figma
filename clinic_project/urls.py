from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from clinic.views import ServiceViewSet, BranchViewSet, DoctorViewSet, PatientViewSet

router = routers.DefaultRouter()
router.register(r'services', ServiceViewSet)
router.register(r'branches', BranchViewSet)
router.register(r'doctors', DoctorViewSet)
router.register(r'patients', PatientViewSet)

# Swagger (drf_yasg)
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
   openapi.Info(
      title="Safe Clinic API",
      default_version='v1',
      description="API для клиники (врачи, филиалы, пациенты, услуги)",
   ),
   public=True,
   permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    # Swagger UI:
    path('swagger(<format>\.json|\.yaml)', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]
