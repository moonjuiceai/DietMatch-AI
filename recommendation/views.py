
from django.shortcuts import render, redirect, get_object_or_404
from django.http import Http404

from .recommender import recommend_foods, load_dataset


# ==========================================
# HALAMAN HOME
# ==========================================
def home(request):

    request.session.pop('diet_goal', None)
    request.session.pop('calculator_completed', None)
    request.session.pop('daily_calories', None)

    return render(request, 'home.html')


# ==========================================
# FITUR KALKULATOR KALORI
# ==========================================
def calculator(request):

    result = None
    error = None

    if request.method == 'POST':

        try:
            gender = request.POST.get('gender')
            age = int(request.POST.get('age'))
            weight = float(request.POST.get('weight'))
            height = float(request.POST.get('height'))
            activity = float(request.POST.get('activity'))

            valid_activities = [1.2, 1.375, 1.55, 1.725, 1.9]

            if (
                gender not in ['male', 'female']
                or not 18 <= age <= 100
                or not 20 <= weight <= 300
                or not 100 <= height <= 250
                or activity not in valid_activities
            ):
                raise ValueError

            # RUMUS MIFFLIN-ST JEOR
            if gender == 'male':

                bmr = (
                    10 * weight
                    + 6.25 * height
                    - 5 * age
                    + 5
                )

            else:

                bmr = (
                    10 * weight
                    + 6.25 * height
                    - 5 * age
                    - 161
                )

            # MENGHITUNG KEBUTUHAN KALORI
            tdee = bmr * activity

            result = round(tdee)

            # SIMPAN STATUS KALKULATOR
            request.session['calculator_completed'] = True
            request.session['daily_calories'] = result

            # RESET TUJUAN DIET SEBELUMNYA
            request.session.pop('diet_goal', None)

        except (ValueError, TypeError):

            error = 'Mohon periksa kembali data yang kamu masukkan.'

            request.session.pop('calculator_completed', None)
            request.session.pop('daily_calories', None)
            request.session.pop('diet_goal', None)

    return render(request, 'calculator.html', {
        'result': result,
        'error': error
    })


# ==========================================
# FITUR PILIHAN TUJUAN DIET
# ==========================================
def goals(request):

    if not request.session.get('calculator_completed'):
        return redirect('calculator')

    selected_goal = None

    goal_names = {
        'low_calorie': 'Low Calorie',
        'high_protein': 'High Protein',
        'balanced_diet': 'Balanced Diet',
        'low_fat': 'Low Fat',
    }

    if request.method == 'POST':

        goal = request.POST.get('goal')

        if goal in goal_names:

            request.session['diet_goal'] = goal

            selected_goal = goal_names[goal]

    return render(request, 'goals.html', {
        'selected_goal': selected_goal
    })


# ==========================================
# FITUR AI FOOD RECOMMENDATION
# ==========================================
def recommendations(request):

    if not request.session.get('calculator_completed'):
        return redirect('calculator')

    daily_calories = request.session.get('daily_calories')

    if not daily_calories:
        return redirect('calculator')

    goal = request.session.get('diet_goal')

    if not goal:
        return redirect('goals')

    try:

        foods = recommend_foods(
            goal=goal,
            daily_calories=daily_calories,
            n=5
        )

        goal_names = {
            'low_calorie': 'Low Calorie',
            'high_protein': 'High Protein',
            'balanced_diet': 'Balanced Diet',
            'low_fat': 'Low Fat',
        }

        selected_goal = goal_names.get(
            goal,
            'Diet Recommendation'
        )

        return render(request, 'recommendation.html', {
            'foods': foods,
            'selected_goal': selected_goal,
            'daily_calories': daily_calories,
        })

    except (ValueError, FileNotFoundError, KeyError) as e:

        return render(request, 'recommendation.html', {
            'foods': [],
            'selected_goal': goal,
            'daily_calories': daily_calories,
            'error': str(e),
        })


# ==========================================
# FITUR FOOD DETAIL
# ==========================================
def food_detail(request, food_id):

    # CEK STATUS KALKULATOR
    if not request.session.get('calculator_completed'):
        return redirect('calculator')

    # CEK TUJUAN DIET
    goal = request.session.get('diet_goal')

    if not goal:
        return redirect('goals')

    try:

        # MEMBACA DATASET KAGGLE
        df = load_dataset()

        # MENCARI MAKANAN BERDASARKAN ID
        food_data = df[
            df['id'].astype(str) == str(food_id)
        ]

        if food_data.empty:
            raise Http404('Makanan tidak ditemukan.')

        food = food_data.iloc[0]

        # MENGAMBIL DATA MAKANAN
        food_detail = {
            'id': int(food['id']),
            'name': str(food['name']),
            'image': str(food['image']),
            'calories': float(food['calories']),
            'proteins': float(food['proteins']),
            'fat': float(food['fat']),
            'carbohydrate': float(food['carbohydrate']),
        }

        goal_names = {
            'low_calorie': 'Low Calorie',
            'high_protein': 'High Protein',
            'balanced_diet': 'Balanced Diet',
            'low_fat': 'Low Fat',
        }

        return render(request, 'food_detail.html', {
            'food': food_detail,
            'selected_goal': goal_names.get(goal, goal),
            'daily_calories': request.session.get('daily_calories'),
        })

    except (ValueError, FileNotFoundError, KeyError):
        raise Http404('Data makanan tidak dapat ditemukan.')


# ==========================================
# FITUR RESET DIET GOALS
# ==========================================
def reset_diet_goal(request):

    request.session.pop('diet_goal', None)
    request.session.pop('calculator_completed', None)
    request.session.pop('daily_calories', None)

    return redirect('home')
