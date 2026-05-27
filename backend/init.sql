"""PostgreSQL initialization script."""

-- Create schema if not exists
CREATE SCHEMA IF NOT EXISTS public;

-- Create extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pg_trgm";

-- Create tables
CREATE TABLE IF NOT EXISTS users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) UNIQUE NOT NULL,
    username VARCHAR(255) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    full_name VARCHAR(255),
    profile_picture_url VARCHAR(500),
    is_active BOOLEAN DEFAULT true,
    is_verified BOOLEAN DEFAULT false,
    is_admin BOOLEAN DEFAULT false,
    dark_mode BOOLEAN DEFAULT true,
    language VARCHAR(10) DEFAULT 'en',
    tts_enabled BOOLEAN DEFAULT true,
    tts_speed FLOAT DEFAULT 1.0,
    ai_sensitivity FLOAT DEFAULT 0.7,
    google_id VARCHAR(255) UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP,
    INDEX idx_users_email (email),
    INDEX idx_users_username (username)
);

CREATE TABLE IF NOT EXISTS translations (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL,
    detected_gesture VARCHAR(255) NOT NULL,
    translated_text TEXT NOT NULL,
    confidence_score FLOAT NOT NULL,
    landmarks JSON,
    session_id VARCHAR(255),
    translation_type VARCHAR(50) DEFAULT 'gesture',
    duration_ms INTEGER,
    audio_generated VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_translations_user_id (user_id),
    INDEX idx_translations_created_at (created_at)
);

CREATE TABLE IF NOT EXISTS gestures (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) UNIQUE NOT NULL,
    description TEXT,
    category VARCHAR(100) NOT NULL,
    training_samples INTEGER DEFAULT 0,
    confidence_score INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_gestures_name (name),
    INDEX idx_gestures_category (category)
);

-- Grant privileges
GRANT ALL PRIVILEGES ON SCHEMA public TO signavision_user;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO signavision_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO signavision_user;
