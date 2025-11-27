CREATE DATABASE instituto_ilave;

USE instituto_ilave;

CREATE TABLE programas (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nombre VARCHAR(100) NOT NULL
);

CREATE TABLE estudiantes (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nombre VARCHAR(100) NOT NULL,
    dni VARCHAR(20) NOT NULL UNIQUE,
    programa_id INT,
    semestre INT,
    matricula_pagada BOOLEAN DEFAULT FALSE,
    fecha_matricula DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (programa_id) REFERENCES programas(id)
);


-- Insertar programas
INSERT INTO programas (nombre) VALUES
('Enfermería Técnica'),
('Mecánica Automotriz'),
('APSTI'),
('Administración de Negocios Internacionales');
