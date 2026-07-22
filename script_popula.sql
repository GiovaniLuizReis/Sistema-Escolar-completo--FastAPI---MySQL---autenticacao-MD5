USE escola;

-- ---------------------------------------------------------
-- Professores
-- ---------------------------------------------------------
INSERT INTO professores (nome, rua, numero, bairro, cidade, estado, telefone) VALUES
('Carlos Eduardo Souza', 'Rua das Acácias', '120', 'Centro', 'Campinas', 'SP', '(19) 99111-2233'),
('Mariana Alves Pereira', 'Av. Brasil', '450', 'Jardim América', 'Campinas', 'SP', '(19) 99222-3344'),
('José Ricardo Lima', 'Rua Sete de Setembro', '78', 'Vila Nova', 'Hortolândia', 'SP', '(19) 99333-4455'),
('Fernanda Costa Rocha', 'Rua das Palmeiras', '15', 'Bonfim', 'Hortolândia', 'SP', '(19) 99444-5566'),
('André Luiz Martins', 'Rua Bahia', '300', 'Centro', 'Sumaré', 'SP', '(19) 99555-6677');

-- ---------------------------------------------------------
-- Alunos
-- ---------------------------------------------------------
INSERT INTO alunos (nome, rua, numero, bairro, cidade, estado, telefone) VALUES
('Ana Beatriz Santos', 'Rua Amazonas', '10', 'Centro', 'Hortolândia', 'SP', '(19) 98111-0001'),
('Bruno Henrique Silva', 'Rua Paraná', '22', 'Jardim Amanda', 'Hortolândia', 'SP', '(19) 98111-0002'),
('Camila Fernandes Dias', 'Rua Goiás', '33', 'Vila Real', 'Hortolândia', 'SP', '(19) 98111-0003'),
('Diego Almeida Rocha', 'Rua Minas Gerais', '44', 'Jardim Nova Europa', 'Campinas', 'SP', '(19) 98111-0004'),
('Eduarda Ramos Costa', 'Rua Ceará', '55', 'Centro', 'Sumaré', 'SP', '(19) 98111-0005'),
('Felipe Nogueira Souza', 'Rua Bahia', '66', 'Jardim São Paulo', 'Sumaré', 'SP', '(19) 98111-0006'),
('Gabriela Martins Lopes', 'Rua Piauí', '77', 'Vila Brasil', 'Monte Mor', 'SP', '(19) 98111-0007'),
('Henrique Barbosa Melo', 'Rua Sergipe', '88', 'Centro', 'Monte Mor', 'SP', '(19) 98111-0008'),
('Isabela Cardoso Teixeira', 'Rua Alagoas', '99', 'Jardim Planalto', 'Hortolândia', 'SP', '(19) 98111-0009'),
('João Pedro Azevedo', 'Rua Pernambuco', '101', 'Vila Esperança', 'Campinas', 'SP', '(19) 98111-0010');

-- ---------------------------------------------------------
-- Disciplinas (cada uma com um professor)
-- ---------------------------------------------------------
INSERT INTO disciplinas (nome, horario, professor_id) VALUES
('Matemática', 'Seg/Qua 08:00-10:00', 1),
('Português', 'Ter/Qui 08:00-10:00', 2),
('História', 'Seg/Qua 10:00-12:00', 3),
('Geografia', 'Ter/Qui 10:00-12:00', 4),
('Ciências', 'Sex 08:00-12:00', 5),
('Inglês', 'Seg/Qua 14:00-16:00', 2);

-- ---------------------------------------------------------
-- Matrículas + notas (4 notas por aluno/disciplina)
-- ---------------------------------------------------------
-- Matemática (disciplina 1)
INSERT INTO matriculas (aluno_id, disciplina_id, nota1, nota2, nota3, nota4) VALUES
(1, 1, 7.5, 8.0, 6.5, 9.0),
(2, 1, 5.0, 4.5, 6.0, 5.5),
(3, 1, 9.0, 8.5, 9.5, 10.0),
(4, 1, 6.0, 7.0, 5.5, 6.5),
(5, 1, 8.0, 7.5, 8.5, 9.0);

-- Português (disciplina 2)
INSERT INTO matriculas (aluno_id, disciplina_id, nota1, nota2, nota3, nota4) VALUES
(1, 2, 8.5, 9.0, 8.0, 8.5),
(2, 2, 6.5, 7.0, 6.0, 6.5),
(6, 2, 7.0, 6.5, 7.5, 8.0),
(7, 2, 5.5, 5.0, 6.0, 5.5),
(8, 2, 9.5, 9.0, 9.5, 10.0);

-- História (disciplina 3)
INSERT INTO matriculas (aluno_id, disciplina_id, nota1, nota2, nota3, nota4) VALUES
(3, 3, 7.0, 7.5, 8.0, 7.5),
(4, 3, 6.0, 6.5, 5.5, 6.0),
(9, 3, 8.5, 8.0, 9.0, 8.5),
(10, 3, 4.5, 5.0, 5.5, 4.0);

-- Geografia (disciplina 4)
INSERT INTO matriculas (aluno_id, disciplina_id, nota1, nota2, nota3, nota4) VALUES
(5, 4, 7.0, 7.0, 7.0, 7.0),
(6, 4, 8.0, 8.5, 7.5, 8.0),
(9, 4, 6.5, 6.0, 7.0, 6.5),
(10, 4, 9.0, 8.5, 9.0, 9.5);

-- Ciências (disciplina 5)
INSERT INTO matriculas (aluno_id, disciplina_id, nota1, nota2, nota3, nota4) VALUES
(1, 5, 6.0, 6.5, 5.0, 6.0),
(2, 5, 7.5, 8.0, 7.0, 7.5),
(7, 5, 9.0, 9.5, 8.5, 9.0),
(8, 5, 5.0, 4.0, 5.5, 5.0);

-- Inglês (disciplina 6)
INSERT INTO matriculas (aluno_id, disciplina_id, nota1, nota2, nota3, nota4) VALUES
(3, 6, 8.0, 7.5, 8.5, 8.0),
(4, 6, 6.5, 7.0, 6.0, 6.5),
(5, 6, 9.5, 9.0, 9.5, 9.0),
(10, 6, 7.0, 6.5, 7.5, 7.0);

-- ---------------------------------------------------------
-- Usuário de acesso ao sistema (senha em MD5)
-- Usuário: admin | Senha: admin123
-- MD5('admin123') = 0192023a7bbd73250516f069df18b500
-- ---------------------------------------------------------
INSERT INTO usuarios (username, senha_md5, nome, ativo) VALUES
('admin', MD5('admin123'), 'Administrador do Sistema', 1),
('secretaria', MD5('secretaria2026'), 'Secretaria Acadêmica', 1);