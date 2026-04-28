from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import HabitViewSet, PublicHabitViewSet, RegisterView, LoginView

router = DefaultRouter()
router.register(r'habits', HabitViewSet, basename='habit')
router.register(r'public_habits', PublicHabitViewSet, basename='public_habit')

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view({'post': 'create'}), name='register'),
    path('login/', LoginView.as_view({'post': 'create'}), name='login'),
]