-- SQLBook: Code
CREATE DATABASE vp2;

USE vp2;

CREATE TABLE pontos (
    id INTEGER PRIMARY KEY AUTO_INCREMENT,
    nome TEXT,
    descricao TEXT,
    valor_uma_pessoa TEXT,
    valor_duas_cinco_pessoas TEXT,
    valor_seis_dez_pessoas TEXT,
    valor_acima_dez_pessoas TEXT,
    descricao_resumida TEXT,
    fotos1 TEXT,
    fotos2 TEXT,
    fotos3 TEXT,
    categoria TEXT,
    grau_dificuldade TEXT,
    distancia TEXT
);

CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY AUTO_INCREMENT,
    nome TEXT,
    email TEXT,
    senha TEXT,
    is_superuser BOOLEAN,
    codigo_recuperacao TEXT
);

CREATE TABLE guias (
    id INTEGER PRIMARY KEY AUTO_INCREMENT,
    nome TEXT,
    formacao TEXT,
    instagram TEXT,
    foto TEXT
);
