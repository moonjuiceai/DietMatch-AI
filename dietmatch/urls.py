
from django.contrib import admin
from django.urls import path
from recommendation import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # HOME
    path('', views.home, name='home'),

    # CALCULATOR
    path('calculator/', views.calculator, name='calculator'),

    # DIET GOALS
    path('goals/', views.goals, name='goals'),

    # FOOD RECOMMENDATION
    path('recommendations/', views.recommendations, name='recommendations'),

    # FOOD DETAIL
    path('food/<int:food_id>/', views.food_detail, name='food_detail'),

    # RESET SESSION
    path('reset-goal/', views.reset_diet_goal, name='reset_diet_goal'),
]
