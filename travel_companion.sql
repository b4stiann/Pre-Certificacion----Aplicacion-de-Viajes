-- =====================================================
-- SCRIPT SQL PARA TRIP BUDDY - COMPAÑERO DE VIAJE
-- =====================================================

-- Este script crea la base de datos y todas las tablas necesarias
-- para la aplicación de compañero de viajes.

-- Crear la base de datos
CREATE DATABASE IF NOT EXISTS travel_companion 
CHARACTER SET utf8mb4 
COLLATE utf8mb4_unicode_ci;

-- Usar la base de datos
USE travel_companion;

-- =====================================================
-- TABLA DE USUARIOS
-- =====================================================
CREATE TABLE IF NOT EXISTS user (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(80) NOT NULL UNIQUE,
    email VARCHAR(120) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================
-- TABLA DE VIAJES
-- =====================================================
CREATE TABLE IF NOT EXISTS trip (
    id INT AUTO_INCREMENT PRIMARY KEY,
    destination VARCHAR(200) NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    creator_id INT NOT NULL,
    FOREIGN KEY (creator_id) REFERENCES user(id) ON DELETE CASCADE
);

-- =====================================================
-- TABLA DE PARTICIPANTES DE VIAJES
-- =====================================================
CREATE TABLE IF NOT EXISTS trip_participants (
    user_id INT NOT NULL,
    trip_id INT NOT NULL,
    PRIMARY KEY (user_id, trip_id),
    FOREIGN KEY (user_id) REFERENCES user(id) ON DELETE CASCADE,
    FOREIGN KEY (trip_id) REFERENCES trip(id) ON DELETE CASCADE
);

-- =====================================================
-- TABLA DE FAVORITOS DE VIAJES
-- =====================================================
CREATE TABLE IF NOT EXISTS trip_favorites (
    user_id INT NOT NULL,
    trip_id INT NOT NULL,
    PRIMARY KEY (user_id, trip_id),
    FOREIGN KEY (user_id) REFERENCES user(id) ON DELETE CASCADE,
    FOREIGN KEY (trip_id) REFERENCES trip(id) ON DELETE CASCADE
);

-- =====================================================
-- ÍNDICES PARA MEJORAR EL RENDIMIENTO
-- =====================================================
CREATE INDEX idx_user_email ON user(email);
CREATE INDEX idx_trip_creator ON trip(creator_id);
CREATE INDEX idx_trip_dates ON trip(start_date, end_date);
CREATE INDEX idx_participants_user ON trip_participants(user_id);
CREATE INDEX idx_participants_trip ON trip_participants(trip_id);
CREATE INDEX idx_favorites_user ON trip_favorites(user_id);
CREATE INDEX idx_favorites_trip ON trip_favorites(trip_id);

-- =====================================================
-- DATOS DE EJEMPLO (OPCIONAL)
-- =====================================================
-- Insertar usuarios de ejemplo
INSERT INTO user (username, email, password_hash) VALUES
('Juan Pérez', 'juan@ejemplo.com', 'pbkdf2:sha256:260000$hash1$example1'),
('María García', 'maria@ejemplo.com', 'pbkdf2:sha256:260000$hash2$example2'),
('Carlos López', 'carlos@ejemplo.com', 'pbkdf2:sha256:260000$hash3$example3');

-- Insertar viajes de ejemplo
INSERT INTO trip (destination, start_date, end_date, notes, creator_id) VALUES
('París, Francia', '2024-12-15', '2024-12-20', 'Tour de la Torre Eiffel y museos', 1),
('Tokio, Japón', '2024-11-10', '2024-11-18', 'Explorar la cultura japonesa', 2),
('Nueva York, Estados Unidos', '2024-10-05', '2024-10-12', 'Broadway y Central Park', 1);

-- Insertar participantes de ejemplo
INSERT INTO trip_participants (user_id, trip_id) VALUES
(2, 1), -- María se une al viaje de Juan a París
(3, 1), -- Carlos se une al viaje de Juan a París
(1, 2); -- Juan se une al viaje de María a Tokio

-- =====================================================
-- CONSULTAS ÚTILES PARA VERIFICAR LOS DATOS
-- =====================================================

-- Ver todos los usuarios
-- SELECT * FROM user;

-- Ver todos los viajes
-- SELECT * FROM trip;

-- Ver participantes de viajes
-- SELECT * FROM trip_participants;

-- Ver viajes con sus creadores
-- SELECT t.*, u.username as creador 
-- FROM trip t 
-- JOIN user u ON t.creator_id = u.id;

-- Ver viajes con participantes
-- SELECT t.destination, u.username as participante
-- FROM trip t
-- JOIN trip_participants tp ON t.id = tp.trip_id
-- JOIN user u ON tp.user_id = u.id;

-- =====================================================
-- INSTRUCCIONES DE USO
-- =====================================================
-- 1. Ejecuta este script en MySQL Workbench o phpMyAdmin
-- 2. La base de datos 'travel_companion' se creará automáticamente
-- 3. Todas las tablas y relaciones estarán listas
-- 4. Los datos de ejemplo se insertarán (opcional)
-- 5. Configura la aplicación con estas credenciales:
--    - Host: localhost
--    - Puerto: 3306
--    - Usuario: tu_usuario_mysql
--    - Contraseña: tu_contraseña_mysql
--    - Base de datos: travel_companion

-- =====================================================
-- FIN DEL SCRIPT
-- =====================================================
