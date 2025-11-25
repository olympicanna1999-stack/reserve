#!/usr/bin/env python3
"""
Скрипт генерации мок-данных для Цифрового реестра олимпийского резерва
Генерирует реалистичные данные с русскими именами и российскими регионами
"""

import random
from datetime import datetime, timedelta
from decimal import Decimal

# Русские имена и фамилии
MALE_FIRST_NAMES = [
    "Алексей", "Артём", "Вадим", "Владимир", "Данил", "Денис", 
    "Дмитрий", "Егор", "Кирилл", "Максим", "Матвей", "Никита", 
    "Олег", "Павел", "Пётр", "Роман", "Сергей", "Станислав"
]

FEMALE_FIRST_NAMES = [
    "София", "Ева", "Анна", "Мария", "Александра", "Виктория", 
    "Алиса", "Полина", "Елена", "Анастасия", "Екатерина", 
    "Елена", "Евгения", "Нина"
]

MALE_LAST_NAMES = [
    "Иванов", "Смирнов", "Кузнецов", "Попов", "Васильев", "Петров", 
    "Соколов", "Михайлов", "Новиков", "Фёдоров", "Морозов", "Волков", 
    "Алексеев", "Лебедев", "Семёнов", "Егоров", "Павлов", "Степанов", "Николаев"
]

FEMALE_LAST_NAMES = [
    "Иванова", "Смирнова", "Кузнецова", "Попова", "Васильева", "Петрова", 
    "Соколова", "Михайлова", "Новикова", "Фёдорова", "Морозова", "Волкова", 
    "Алексеева", "Лебедева", "Семёнова", "Егорова", "Павлова", "Степанова", "Николаева"
]

MIDDLE_NAMES_MALE = [
    "Александрович", "Андреевич", "Владимирович", "Дмитриевич", 
    "Евгеньевич", "Иванович", "Михайлович", "Николаевич", 
    "Олегович", "Петрович", "Сергеевич", "Юрьевич"
]

MIDDLE_NAMES_FEMALE = [
    "Александровна", "Андреевна", "Владимировна", "Дмитриевна", 
    "Евгеньевна", "Ивановна", "Михайловна", "Николаевна", 
    "Олеговна", "Петровна", "Сергеевна", "Юрьевна"
]

# Российские регионы
REGIONS = [
    ("Москва", "Центральный"),
    ("Санкт-Петербург", "Северо-Западный"),
    ("Московская область", "Центральный"),
    ("Краснодарский край", "Южный"),
    ("Свердловская область", "Уральский"),
    ("Новосибирская область", "Сибирский"),
    ("Татарстан", "Приволжский"),
    ("Красноярский край", "Сибирский"),
    ("Пермский край", "Приволжский"),
    ("Челябинская область", "Уральский"),
    ("Самарская область", "Приволжский"),
    ("Ростовская область", "Южный"),
    ("Башкортостан", "Приволжский"),
    ("Нижегородская область", "Приволжский"),
    ("Тюменская область", "Уральский"),
    ("Кемеровская область", "Сибирский"),
    ("Удмуртия", "Приволжский"),
    ("Ярославская область", "Центральный"),
    ("Алтайский край", "Сибирский"),
    ("Томская область", "Сибирский")
]

# Виды спорта
SPORTS = [
    ("Лыжные гонки", "Олимпийский", "Федерация лыжных гонок России"),
    ("Биатлон", "Олимпийский", "Союз биатлонистов России"),
    ("Лёгкая атлетика", "Олимпийский", "Всероссийская федерация лёгкой атлетики"),
    ("Плавание", "Олимпийский", "Всероссийская федерация плавания"),
    ("Гребля на байдарках и каноэ", "Олимпийский", "Всероссийская федерация гребли"),
    ("Велоспорт", "Олимпийский", "Федерация велосипедного спорта России"),
    ("Конькобежный спорт", "Олимпийский", "Федерация конькобежного спорта России"),
    ("Фигурное катание", "Олимпийский", "Федерация фигурного катания на коньках России"),
    ("Хоккей", "Олимпийский", "Федерация хоккея России"),
    ("Футбол", "Олимпийский", "Российский футбольный союз")
]

# Спортивные разряды
SPORTS_RANKS = ["МС", "КМС", "1 разряд", "2 разряд", "1 юношеский разряд"]

# Типы соревнований
COMPETITION_LEVELS = [
    "Чемпионат России",
    "Первенство России",
    "Кубок России",
    "Всероссийские соревнования",
    "Чемпионат мира",
    "Кубок мира",
    "Первенство Европы",
    "Международный турнир"
]

def generate_regions_sql():
    """Генерация SQL для вставки регионов"""
    sql = "-- Вставка регионов\n"
    for name, district in REGIONS:
        sql += f"INSERT INTO regions (name, federal_district) VALUES ('{name}', '{district}');\n"
    return sql

def generate_sports_sql():
    """Генерация SQL для вставки видов спорта"""
    sql = "-- Вставка видов спорта\n"
    for name, category, federation in SPORTS:
        sql += f"INSERT INTO sports (name, category, federation_name) VALUES ('{name}', '{category}', '{federation}');\n"
    return sql

def generate_users_sql():
    """Генерация SQL для вставки пользователей"""
    sql = "-- Вставка пользователей\n"
    # Пароль для всех: "password123" (хеш bcrypt)
    password_hash = "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyB3YvkpEqQW"
    
    # Администратор
    sql += f"INSERT INTO users (username, password_hash, email, role, is_active) VALUES ('admin', '{password_hash}', 'admin@olympic-reserve.ru', 'admin', TRUE);\n"
    
    # Кураторы по видам спорта
    curators = [
        ("curator_ski", "curator.ski@olympic-reserve.ru", 1),
        ("curator_biathlon", "curator.biathlon@olympic-reserve.ru", 2),
        ("curator_athletics", "curator.athletics@olympic-reserve.ru", 3),
        ("curator_swimming", "curator.swimming@olympic-reserve.ru", 4)
    ]
    
    for username, email, sport_id in curators:
        sql += f"INSERT INTO users (username, password_hash, email, role, sport_id, is_active) VALUES ('{username}', '{password_hash}', '{email}', 'curator', {sport_id}, TRUE);\n"
    
    return sql

def generate_athlete_name(gender):
    """Генерация полного имени спортсмена"""
    if gender == "male":
        first_name = random.choice(MALE_FIRST_NAMES)
        last_name = random.choice(MALE_LAST_NAMES)
        middle_name = random.choice(MIDDLE_NAMES_MALE)
    else:
        first_name = random.choice(FEMALE_FIRST_NAMES)
        last_name = random.choice(FEMALE_LAST_NAMES)
        middle_name = random.choice(MIDDLE_NAMES_FEMALE)
    
    return first_name, last_name, middle_name

def generate_birth_date():
    """Генерация даты рождения (возраст 16-25 лет)"""
    today = datetime.now()
    years_ago = random.randint(16, 25)
    birth_date = today - timedelta(days=years_ago * 365 + random.randint(0, 364))
    return birth_date.strftime("%Y-%m-%d")

def generate_athletes_sql(count=50):
    """Генерация SQL для вставки спортсменов"""
    sql = "-- Вставка спортсменов\n"
    
    for i in range(count):
        gender = random.choice(["male", "female"])
        first_name, last_name, middle_name = generate_athlete_name(gender)
        birth_date = generate_birth_date()
        sport_id = random.randint(1, len(SPORTS))
        region_id = random.randint(1, len(REGIONS))
        
        coach_first = random.choice(MALE_FIRST_NAMES + FEMALE_FIRST_NAMES)
        coach_last = random.choice(MALE_LAST_NAMES + FEMALE_LAST_NAMES)
        coach_name = f"{coach_last} {coach_first}"
        
        rank = random.choice(SPORTS_RANKS)
        phone = f"+7{random.randint(9000000000, 9999999999)}"
        email = f"{last_name.lower()}.{first_name.lower()}@mail.ru"
        
        program_start = (datetime.now() - timedelta(days=random.randint(180, 730))).strftime("%Y-%m-%d")
        status = random.choice(["active", "active", "active", "active", "suspended"])  # Больше активных
        
        sql += f"""INSERT INTO athletes (last_name, first_name, middle_name, birth_date, gender, sport_id, region_id, 
        phone, email, coach_name, coach_phone, sports_rank, program_start_date, program_status, status_update_date) 
        VALUES ('{last_name}', '{first_name}', '{middle_name}', '{birth_date}', '{gender}', {sport_id}, {region_id}, 
        '{phone}', '{email}', '{coach_name}', '+79{random.randint(100000000, 999999999)}', '{rank}', '{program_start}', '{status}', '{program_start}');\n"""
    
    return sql

def generate_sport_results_sql(athlete_count=50):
    """Генерация SQL для спортивных результатов (2 года истории)"""
    sql = "-- Вставка спортивных результатов\n"
    
    disciplines_by_sport = {
        1: ["Спринт классика 1.4 км", "Гонка преследования 10 км", "Масс-старт 15 км", "Скиатлон 15+15 км"],
        2: ["Спринт 10 км", "Гонка преследования 12.5 км", "Индивидуальная гонка 20 км"],
        3: ["100 м", "200 м", "400 м", "800 м", "1500 м", "5000 м", "10000 м"],
        4: ["50 м вольный стиль", "100 м вольный стиль", "200 м вольный стиль", "100 м брасс", "200 м комплекс"],
        5: ["200 м байдарка-одиночка", "500 м байдарка-одиночка", "1000 м байдарка-одиночка"],
        6: ["Спринт 200 м", "Гонка преследования", "Групповая гонка", "Индивидуальная гонка"],
        7: ["500 м", "1000 м", "1500 м", "3000 м", "5000 м"],
        8: ["Короткая программа", "Произвольная программа"],
        9: ["Матч"], 
        10: ["Матч"]
    }
    
    for athlete_id in range(1, athlete_count + 1):
        sport_id = (athlete_id % len(SPORTS)) + 1
        disciplines = disciplines_by_sport.get(sport_id, ["Соревнование"])
        
        # Генерируем 10-20 результатов за 2 года
        num_results = random.randint(10, 20)
        for _ in range(num_results):
            days_ago = random.randint(0, 730)
            comp_date = (datetime.now() - timedelta(days=days_ago)).strftime("%Y-%m-%d")
            
            comp_name = f"{random.choice(COMPETITION_LEVELS)}"
            comp_level = random.choice(COMPETITION_LEVELS)
            location = random.choice([r[0] for r in REGIONS])
            
            discipline = random.choice(disciplines)
            
            # Генерируем результат в зависимости от вида спорта
            if sport_id in [1, 2, 3, 4, 5, 7]:  # Временные виды спорта
                minutes = random.randint(2, 45)
                seconds = random.randint(0, 59)
                hundredths = random.randint(0, 99)
                result = f"{minutes:02d}:{seconds:02d}.{hundredths:02d}"
                result_numeric = minutes * 60 + seconds + hundredths / 100
            elif sport_id == 8:  # Фигурное катание - баллы
                result_numeric = round(random.uniform(60.0, 95.0), 2)
                result = f"{result_numeric} баллов"
            else:
                result = "участие"
                result_numeric = 0
            
            place = random.randint(1, 30)
            points = round(random.uniform(50, 1000), 2)
            is_pb = "TRUE" if random.random() < 0.15 else "FALSE"
            
            sql += f"""INSERT INTO sport_results (athlete_id, competition_date, competition_name, competition_level, location, 
            discipline, result, result_numeric, place, points, is_personal_best) 
            VALUES ({athlete_id}, '{comp_date}', '{comp_name}', '{comp_level}', '{location}', '{discipline}', 
            '{result}', {result_numeric}, {place}, {points}, {is_pb});\n"""
    
    return sql

def generate_functional_tests_sql(athlete_count=50):
    """Генерация SQL для функциональных тестов"""
    sql = "-- Вставка функциональных тестов\n"
    
    for athlete_id in range(1, athlete_count + 1):
        # Генерируем 4-8 тестирований за 2 года
        num_tests = random.randint(4, 8)
        
        base_height = random.uniform(165, 190)
        base_weight = random.uniform(60, 85)
        
        for i in range(num_tests):
            days_ago = random.randint(0, 730)
            test_date = (datetime.now() - timedelta(days=days_ago)).strftime("%Y-%m-%d")
            
            # Небольшие вариации в показателях
            height = round(base_height + random.uniform(-1, 1), 1)
            weight = round(base_weight + random.uniform(-3, 3), 2)
            body_fat = round(random.uniform(8, 18), 2)
            fat_free_mass = round(weight * (100 - body_fat) / 100, 2)
            
            vo2_max_abs = round(random.uniform(4000, 6000), 2)
            vo2_max_rel = round(vo2_max_abs / weight, 2)
            pano = round(random.uniform(75, 90), 2)
            
            resting_hr = random.randint(40, 60)
            max_hr = random.randint(180, 205)
            
            # Пульсовые зоны
            z1_low, z1_high = int(max_hr * 0.6), int(max_hr * 0.7)
            z2_low, z2_high = z1_high, int(max_hr * 0.8)
            z3_low, z3_high = z2_high, int(max_hr * 0.87)
            z4_low, z4_high = z3_high, int(max_hr * 0.93)
            z5_low, z5_high = z4_high, max_hr
            
            dyno_left = round(random.uniform(40, 65), 1)
            dyno_right = round(random.uniform(40, 65), 1)
            
            lung_volume = random.randint(4500, 7000)
            lactate = round(random.uniform(2.0, 12.0), 2)
            
            tester_name = f"{random.choice(MALE_LAST_NAMES)} {random.choice(MALE_FIRST_NAMES)}"
            
            sql += f"""INSERT INTO functional_tests (athlete_id, test_date, test_type, height_cm, weight_kg, 
            body_fat_percent, fat_free_mass_kg, vo2_max_absolute, vo2_max_relative, pano_threshold, 
            resting_hr, max_hr, zone1_low, zone1_high, zone2_low, zone2_high, zone3_low, zone3_high, 
            zone4_low, zone4_high, zone5_low, zone5_high, dynamometry_left_kg, dynamometry_right_kg, 
            lung_volume_ml, lactate_mmol, tester_name) 
            VALUES ({athlete_id}, '{test_date}', 'Комплексное тестирование', {height}, {weight}, {body_fat}, 
            {fat_free_mass}, {vo2_max_abs}, {vo2_max_rel}, {pano}, {resting_hr}, {max_hr}, 
            {z1_low}, {z1_high}, {z2_low}, {z2_high}, {z3_low}, {z3_high}, {z4_low}, {z4_high}, 
            {z5_low}, {z5_high}, {dyno_left}, {dyno_right}, {lung_volume}, {lactate}, '{tester_name}');\n"""
    
    return sql

def generate_medical_data_sql(athlete_count=50):
    """Генерация SQL для медицинских данных"""
    sql = "-- Вставка медицинских данных\n"
    
    for athlete_id in range(1, athlete_count + 1):
        # Генерируем 3-6 медосмотров за 2 года
        num_exams = random.randint(3, 6)
        
        for _ in range(num_exams):
            days_ago = random.randint(0, 730)
            exam_date = (datetime.now() - timedelta(days=days_ago)).strftime("%Y-%m-%d")
            
            exam_type = random.choice(["Плановый осмотр", "УЗИ сердца", "Анализы крови", "ЭКГ"])
            
            hemoglobin = round(random.uniform(130, 165), 1)
            hematocrit = round(random.uniform(40, 50), 2)
            
            ecg_rhythm = random.choice(["Синусовый ритм", "Синусовая аритмия", "Синусовая брадикардия"])
            ecg_hr = random.randint(45, 70)
            ecg_conclusion = "Вариант нормы для спортсмена"
            
            heart_mass = random.randint(180, 280)
            stroke_volume = random.randint(80, 130)
            ejection_fraction = round(random.uniform(55, 70), 1)
            
            fvc = random.randint(4500, 7000)
            fev1 = random.randint(4000, 6500)
            
            doctor_name = f"{random.choice(MALE_LAST_NAMES)} {random.choice(MALE_FIRST_NAMES)}"
            recommendations = random.choice([
                "Допущен к тренировкам без ограничений",
                "Рекомендован контроль пульсовых зон",
                "Рекомендовано увеличение объема аэробных нагрузок"
            ])
            
            cleared = "TRUE" if random.random() < 0.95 else "FALSE"
            clearance_date = (datetime.strptime(exam_date, "%Y-%m-%d") + timedelta(days=180)).strftime("%Y-%m-%d")
            
            sql += f"""INSERT INTO medical_data (athlete_id, examination_date, examination_type, hemoglobin_g_l, 
            hematocrit_percent, ecg_rhythm, ecg_hr, ecg_conclusion, heart_lv_mass_g, heart_stroke_volume_ml, 
            heart_ejection_fraction_percent, spirometry_fvc_ml, spirometry_fev1_ml, doctor_name, 
            doctor_recommendations, cleared_for_training, clearance_expiry_date) 
            VALUES ({athlete_id}, '{exam_date}', '{exam_type}', {hemoglobin}, {hematocrit}, '{ecg_rhythm}', 
            {ecg_hr}, '{ecg_conclusion}', {heart_mass}, {stroke_volume}, {ejection_fraction}, {fvc}, {fev1}, 
            '{doctor_name}', '{recommendations}', {cleared}, '{clearance_date}');\n"""
    
    return sql

def generate_development_plans_sql(athlete_count=50):
    """Генерация SQL для планов развития"""
    sql = "-- Вставка планов развития\n"
    
    for athlete_id in range(1, athlete_count + 1):
        # Генерируем 1-2 плана
        num_plans = random.randint(1, 2)
        
        for _ in range(num_plans):
            days_ago_start = random.randint(30, 600)
            start_date = (datetime.now() - timedelta(days=days_ago_start)).strftime("%Y-%m-%d")
            
            period = random.choice(["3 месяца", "6 месяцев", "12 месяцев"])
            period_days = {"3 месяца": 90, "6 месяцев": 180, "12 месяцев": 365}[period]
            end_date = (datetime.strptime(start_date, "%Y-%m-%d") + timedelta(days=period_days)).strftime("%Y-%m-%d")
            
            target_rank = random.choice(["МС", "КМС", "Кандидат в сборную России"])
            target_position = random.randint(1, 20)
            target_competition = random.choice(["Чемпионат России", "Кубок мира", "Первенство Европы"])
            target_result = "Топ-10"
            
            tasks = "Увеличение объема тренировок, улучшение техники, работа над выносливостью"
            support = "Финансирование участия в соревнованиях, оплата тренировочных сборов, экипировка"
            
            key_comps = "Первенство России (февраль), Кубок России (март), Чемпионат России (апрель)"
            training_camps = "УТС Кавказ (январь, 14 дней), УТС Финляндия (март, 10 дней)"
            
            metrics = "Результаты на контрольных соревнованиях, динамика VO2max, стабильность результатов"
            
            curator = f"{random.choice(MALE_LAST_NAMES)} {random.choice(MALE_FIRST_NAMES)}"
            status = random.choice(["active", "completed"])
            
            sql += f"""INSERT INTO development_plans (athlete_id, plan_start_date, plan_end_date, plan_period, 
            target_rank, target_rating_position, target_competition, target_result, tasks_description, 
            support_measures, key_competitions, training_camps, progress_metrics, curator_name, status) 
            VALUES ({athlete_id}, '{start_date}', '{end_date}', '{period}', '{target_rank}', {target_position}, 
            '{target_competition}', '{target_result}', '{tasks}', '{support}', '{key_comps}', '{training_camps}', 
            '{metrics}', '{curator}', '{status}');\n"""
    
    return sql

def generate_documents_sql(athlete_count=50):
    """Генерация SQL для документов"""
    sql = "-- Вставка документов\n"
    
    doc_types = [
        "Согласие на обработку персональных данных",
        "Медицинская справка о допуске",
        "Соглашение участия в программе"
    ]
    
    for athlete_id in range(1, athlete_count + 1):
        for doc_type in doc_types:
            days_ago = random.randint(30, 365)
            upload_date = (datetime.now() - timedelta(days=days_ago)).strftime("%Y-%m-%d")
            expiry_date = (datetime.now() + timedelta(days=random.randint(30, 730))).strftime("%Y-%m-%d")
            
            status = "valid" if random.random() < 0.9 else "pending"
            uploaded_by = f"{random.choice(MALE_LAST_NAMES)} {random.choice(MALE_FIRST_NAMES)}"
            
            sql += f"""INSERT INTO documents (athlete_id, document_type, document_name, upload_date, 
            expiry_date, status, uploaded_by) 
            VALUES ({athlete_id}, '{doc_type}', '{doc_type} - спортсмен {athlete_id}', '{upload_date}', 
            '{expiry_date}', '{status}', '{uploaded_by}');\n"""
    
    return sql

def generate_all_mock_data():
    """Генерация всех мок-данных"""
    sql = "-- ================================================\n"
    sql += "-- Мок-данные для Цифрового реестра олимпийского резерва\n"
    sql += "-- Сгенерировано автоматически\n"
    sql += f"-- Дата: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    sql += "-- ================================================\n\n"
    
    sql += generate_regions_sql() + "\n"
    sql += generate_sports_sql() + "\n"
    sql += generate_users_sql() + "\n"
    sql += generate_athletes_sql(50) + "\n"
    sql += generate_sport_results_sql(50) + "\n"
    sql += generate_functional_tests_sql(50) + "\n"
    sql += generate_medical_data_sql(50) + "\n"
    sql += generate_development_plans_sql(50) + "\n"
    sql += generate_documents_sql(50) + "\n"
    
    return sql

if __name__ == "__main__":
    mock_data_sql = generate_all_mock_data()
    
    with open("database/mock_data.sql", "w", encoding="utf-8") as f:
        f.write(mock_data_sql)
    
    print("✅ Мок-данные успешно сгенерированы в файл database/mock_data.sql")
    print(f"📊 Объем данных: {len(mock_data_sql)} символов")
