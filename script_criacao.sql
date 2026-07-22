-- =========================================================
-- Banco de dados: Escola
-- =========================================================
DROP DATABASE IF EXISTS escola;
CREATE DATABASE escola CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE escola;
 
-- ---------------------------------------------------------
-- Tabela de alunos
-- ---------------------------------------------------------
CREATE TABLE alunos (
    id        INT AUTO_INCREMENT PRIMARY KEY,
    nome      VARCHAR(150) NOT NULL,
    rua       VARCHAR(150),
    numero    VARCHAR(10),
    bairro    VARCHAR(100),
    cidade    VARCHAR(100),
    estado    CHAR(2),
    telefone  VARCHAR(20)
) ENGINE=InnoDB;
 
-- ---------------------------------------------------------
-- Tabela de professores
-- ---------------------------------------------------------
CREATE TABLE professores (
    id        INT AUTO_INCREMENT PRIMARY KEY,
    nome      VARCHAR(150) NOT NULL,
    rua       VARCHAR(150),
    numero    VARCHAR(10),
    bairro    VARCHAR(100),
    cidade    VARCHAR(100),
    estado    CHAR(2),
    telefone  VARCHAR(20)
) ENGINE=InnoDB;
 
-- ---------------------------------------------------------
-- Tabela de disciplinas (cada disciplina tem 1 professor)
-- ---------------------------------------------------------
CREATE TABLE disciplinas (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    nome          VARCHAR(150) NOT NULL,
    horario       VARCHAR(50),
    professor_id  INT NOT NULL,
    CONSTRAINT fk_disciplina_professor
        FOREIGN KEY (professor_id) REFERENCES professores(id)
        ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB;
 
-- ---------------------------------------------------------
-- Tabela de matrículas (N:N entre alunos e disciplinas)
-- Guarda as 4 notas de cada aluno em cada disciplina
-- ---------------------------------------------------------
CREATE TABLE matriculas (
    id             INT AUTO_INCREMENT PRIMARY KEY,
    aluno_id       INT NOT NULL,
    disciplina_id  INT NOT NULL,
    nota1          DECIMAL(4,2),
    nota2          DECIMAL(4,2),
    nota3          DECIMAL(4,2),
    nota4          DECIMAL(4,2),
    UNIQUE KEY uq_aluno_disciplina (aluno_id, disciplina_id),
    CONSTRAINT fk_matricula_aluno
        FOREIGN KEY (aluno_id) REFERENCES alunos(id)
        ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_matricula_disciplina
        FOREIGN KEY (disciplina_id) REFERENCES disciplinas(id)
        ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB;
 
-- ---------------------------------------------------------
-- Tabela de usuários (login do sistema, senha em MD5)
-- ---------------------------------------------------------
CREATE TABLE usuarios (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    username   VARCHAR(50) UNIQUE NOT NULL,
    senha_md5  CHAR(32) NOT NULL,
    nome       VARCHAR(150),
    ativo      TINYINT(1) DEFAULT 1
) ENGINE=InnoDB;
 
-- Índices auxiliares
CREATE INDEX idx_disciplinas_professor ON disciplinas(professor_id);
CREATE INDEX idx_matriculas_aluno ON matriculas(aluno_id);
CREATE INDEX idx_matriculas_disciplina ON matriculas(disciplina_id);