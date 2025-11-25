-- Цифровой реестр олимпийского резерва - SQL Schema
-- PostgreSQL Database Schema

-- Удаление таблиц если существуют (для пересоздания)
DROP TABLE IF EXISTS documents CASCADE;
DROP TABLE IF EXISTS development_plans CASCADE;
DROP TABLE IF EXISTS functional_tests CASCADE;
DROP TABLE IF EXISTS medical_data CASCADE;
DROP TABLE IF EXISTS sport_results CASCADE;
DROP TABLE IF EXISTS athletes CASCADE;
DROP TABLE IF EXISTS users CASCADE;
DROP TABLE IF EXISTS sports CASCADE;
DROP TABLE IF EXISTS regions CASCADE;

-- Таблица регионов России
CREATE TABLE regions (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    federal_district VARCHAR(100)
);

-- Таблица видов спорта
CREATE TABLE sports (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    category VARCHAR(50) NOT NULL, -- Олимпийский, Паралимпийский, Неолимпийский
    federation_name VARCHAR(200)
);

-- Таблица пользователей системы
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    email VARCHAR(100) UNIQUE,
    role VARCHAR(20) NOT NULL CHECK (role IN ('admin', 'curator', 'athlete')),
    sport_id INTEGER REFERENCES sports(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE
);

-- Таблица спортсменов
CREATE TABLE athletes (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    last_name VARCHAR(100) NOT NULL,
    first_name VARCHAR(100) NOT NULL,
    middle_name VARCHAR(100),
    birth_date DATE NOT NULL,
    gender VARCHAR(10) NOT NULL CHECK (gender IN ('male', 'female')),
    sport_id INTEGER NOT NULL REFERENCES sports(id),
    region_id INTEGER REFERENCES regions(id),
    photo_url VARCHAR(500),
    
    -- Контактная информация
    phone VARCHAR(20),
    email VARCHAR(100),
    address TEXT,
    
    -- Спортивная информация
    coach_name VARCHAR(200),
    coach_phone VARCHAR(20),
    sports_rank VARCHAR(50), -- МС, КМС, 1 разряд, и т.д.
    
    -- История участия в программе
    program_start_date DATE,
    program_status VARCHAR(50) CHECK (program_status IN ('active', 'suspended', 'excluded')),
    status_update_date DATE,
    status_reason TEXT,
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Таблица спортивных результатов
CREATE TABLE sport_results (
    id SERIAL PRIMARY KEY,
    athlete_id INTEGER NOT NULL REFERENCES athletes(id) ON DELETE CASCADE,
    competition_date DATE NOT NULL,
    competition_name VARCHAR(300) NOT NULL,
    competition_level VARCHAR(100), -- Первенство России, Кубок России, Международные и т.д.
    location VARCHAR(200),
    
    -- Результаты
    discipline VARCHAR(200), -- Дисциплина/дистанция
    result VARCHAR(100), -- Время, баллы, метры и т.д.
    result_numeric DECIMAL(10, 3), -- Числовое значение для сортировки
    place INTEGER,
    points DECIMAL(10, 2), -- Очки по системе ФСПУ или другой
    
    -- Дополнительная информация
    is_personal_best BOOLEAN DEFAULT FALSE,
    weather_conditions TEXT,
    notes TEXT,
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Индекс для быстрого поиска результатов спортсмена
CREATE INDEX idx_sport_results_athlete ON sport_results(athlete_id, competition_date DESC);

-- Таблица функциональных и физических показателей
CREATE TABLE functional_tests (
    id SERIAL PRIMARY KEY,
    athlete_id INTEGER NOT NULL REFERENCES athletes(id) ON DELETE CASCADE,
    test_date DATE NOT NULL,
    test_type VARCHAR(100) NOT NULL, -- VO2max, PANO, Anthropometry, Strength, etc.
    
    -- Антропометрия
    height_cm DECIMAL(5, 1),
    weight_kg DECIMAL(5, 2),
    body_fat_percent DECIMAL(4, 2),
    fat_free_mass_kg DECIMAL(5, 2),
    
    -- Кардио-респираторные показатели
    vo2_max_absolute DECIMAL(6, 2), -- мл/мин
    vo2_max_relative DECIMAL(5, 2), -- мл/кг/мин
    pano_threshold DECIMAL(5, 2), -- % от VO2max
    resting_hr INTEGER, -- ЧСС покоя
    max_hr INTEGER, -- ЧСС максимальная
    
    -- Пульсовые зоны (границы зон в % от максимального ЧСС)
    zone1_low INTEGER,
    zone1_high INTEGER,
    zone2_low INTEGER,
    zone2_high INTEGER,
    zone3_low INTEGER,
    zone3_high INTEGER,
    zone4_low INTEGER,
    zone4_high INTEGER,
    zone5_low INTEGER,
    zone5_high INTEGER,
    
    -- Силовые показатели
    dynamometry_left_kg DECIMAL(5, 1),
    dynamometry_right_kg DECIMAL(5, 1),
    
    -- Дополнительные показатели
    lung_volume_ml INTEGER,
    lactate_mmol DECIMAL(4, 2),
    
    -- Комментарии специалиста
    tester_name VARCHAR(200),
    notes TEXT,
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_functional_tests_athlete ON functional_tests(athlete_id, test_date DESC);

-- Таблица медико-биологических данных
CREATE TABLE medical_data (
    id SERIAL PRIMARY KEY,
    athlete_id INTEGER NOT NULL REFERENCES athletes(id) ON DELETE CASCADE,
    examination_date DATE NOT NULL,
    examination_type VARCHAR(100), -- Плановый осмотр, УЗИ сердца, ЭКГ, Анализы крови
    
    -- Анализы крови
    hemoglobin_g_l DECIMAL(5, 1),
    hematocrit_percent DECIMAL(4, 2),
    erythrocytes DECIMAL(4, 2),
    leukocytes DECIMAL(4, 2),
    
    -- ЭКГ
    ecg_rhythm VARCHAR(100),
    ecg_hr INTEGER,
    ecg_conclusion TEXT,
    
    -- УЗИ сердца
    heart_lv_mass_g INTEGER, -- Масса левого желудочка
    heart_stroke_volume_ml INTEGER, -- Ударный объем
    heart_ejection_fraction_percent DECIMAL(4, 1),
    
    -- Спирометрия (дублирование из functional_tests для удобства)
    spirometry_fvc_ml INTEGER, -- Форсированная жизненная емкость легких
    spirometry_fev1_ml INTEGER, -- Объем форсированного выдоха за 1 сек
    
    -- История травм и заболеваний
    injury_illness_history TEXT,
    current_injuries TEXT,
    
    -- Рекомендации врача
    doctor_name VARCHAR(200),
    doctor_recommendations TEXT,
    training_restrictions TEXT,
    medications TEXT,
    
    -- Допуск к тренировкам
    cleared_for_training BOOLEAN DEFAULT TRUE,
    clearance_expiry_date DATE,
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_medical_data_athlete ON medical_data(athlete_id, examination_date DESC);

-- Таблица индивидуальных планов развития
CREATE TABLE development_plans (
    id SERIAL PRIMARY KEY,
    athlete_id INTEGER NOT NULL REFERENCES athletes(id) ON DELETE CASCADE,
    plan_start_date DATE NOT NULL,
    plan_end_date DATE NOT NULL,
    plan_period VARCHAR(50), -- 3 месяца, 6 месяцев, 12 месяцев
    
    -- Целевые ориентиры
    target_rank VARCHAR(100), -- Целевой разряд
    target_rating_position INTEGER, -- Место в рейтинге
    target_competition VARCHAR(300), -- Целевое соревнование
    target_result VARCHAR(200), -- Целевой результат
    
    -- Задачи и меры поддержки
    tasks_description TEXT,
    support_measures TEXT, -- Финансирование, сборы, экипировка и т.д.
    
    -- Календарь
    key_competitions TEXT, -- JSON или текстовый список ключевых соревнований
    training_camps TEXT, -- Список запланированных сборов
    
    -- Метрики прогресса
    progress_metrics TEXT, -- JSON или текстовый список метрик для оценки
    progress_notes TEXT,
    
    -- Автор плана и статус
    curator_name VARCHAR(200),
    status VARCHAR(50) CHECK (status IN ('draft', 'active', 'completed', 'cancelled')),
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_development_plans_athlete ON development_plans(athlete_id, plan_start_date DESC);

-- Таблица документов
CREATE TABLE documents (
    id SERIAL PRIMARY KEY,
    athlete_id INTEGER NOT NULL REFERENCES athletes(id) ON DELETE CASCADE,
    document_type VARCHAR(100) NOT NULL, -- Согласие, Медсправка, Соглашение
    document_name VARCHAR(300) NOT NULL,
    file_path VARCHAR(500),
    file_url VARCHAR(500),
    upload_date DATE NOT NULL,
    expiry_date DATE,
    
    -- Статус документа
    status VARCHAR(50) CHECK (status IN ('valid', 'expired', 'pending')),
    
    notes TEXT,
    uploaded_by VARCHAR(200),
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_documents_athlete ON documents(athlete_id);

-- Создание триггера для автоматического обновления updated_at
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER update_athletes_updated_at BEFORE UPDATE ON athletes
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_development_plans_updated_at BEFORE UPDATE ON development_plans
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Создание представлений для удобства

-- Представление полного профиля спортсмена
CREATE VIEW athlete_full_profile AS
SELECT 
    a.id,
    a.last_name,
    a.first_name,
    a.middle_name,
    a.birth_date,
    EXTRACT(YEAR FROM AGE(a.birth_date)) as age,
    a.gender,
    s.name as sport_name,
    r.name as region_name,
    a.coach_name,
    a.sports_rank,
    a.program_status,
    u.username,
    u.email as user_email
FROM athletes a
LEFT JOIN sports s ON a.sport_id = s.id
LEFT JOIN regions r ON a.region_id = r.id
LEFT JOIN users u ON a.user_id = u.id;

-- Представление последних результатов спортсменов
CREATE VIEW latest_results AS
SELECT DISTINCT ON (athlete_id)
    sr.athlete_id,
    sr.competition_date,
    sr.competition_name,
    sr.discipline,
    sr.result,
    sr.place
FROM sport_results sr
ORDER BY athlete_id, competition_date DESC;

-- Представление последних медицинских данных
CREATE VIEW latest_medical_data AS
SELECT DISTINCT ON (athlete_id)
    md.athlete_id,
    md.examination_date,
    md.hemoglobin_g_l,
    md.hematocrit_percent,
    md.cleared_for_training,
    md.doctor_recommendations
FROM medical_data md
ORDER BY athlete_id, examination_date DESC;

COMMENT ON TABLE athletes IS 'Основная таблица с персональными данными спортсменов олимпийского резерва';
COMMENT ON TABLE sport_results IS 'История спортивных результатов на соревнованиях';
COMMENT ON TABLE functional_tests IS 'Результаты функциональных и физических тестирований';
COMMENT ON TABLE medical_data IS 'Медико-биологические данные и результаты медицинских осмотров';
COMMENT ON TABLE development_plans IS 'Индивидуальные планы развития спортсменов';
COMMENT ON TABLE documents IS 'Документы спортсменов (согласия, справки, соглашения)';
