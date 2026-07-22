"""
Popula o banco de dados via SQLAlchemy (alternativa ao sql/seed.sql).

Uso:
    python populate.py

Requer que as tabelas já existam (rode antes: mysql < sql/schema.sql
ou deixe o FastAPI criar automaticamente ao subir a aplicação).
"""
import hashlib
from app.database import SessionLocal, engine, Base
from app.models import Aluno, Professor, Disciplina, Matricula, Usuario


def md5(texto: str) -> str:
    return hashlib.md5(texto.encode("utf-8")).hexdigest()


def run():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    if db.query(Aluno).count() > 0:
        print("Banco já populado. Nada a fazer.")
        db.close()
        return

    # ---------------- Professores ----------------
    professores = [
        Professor(nome="Carlos Eduardo Souza", rua="Rua das Acácias", numero="120",
                   bairro="Centro", cidade="Campinas", estado="SP", telefone="(19) 99111-2233"),
        Professor(nome="Mariana Alves Pereira", rua="Av. Brasil", numero="450",
                   bairro="Jardim América", cidade="Campinas", estado="SP", telefone="(19) 99222-3344"),
        Professor(nome="José Ricardo Lima", rua="Rua Sete de Setembro", numero="78",
                   bairro="Vila Nova", cidade="Hortolândia", estado="SP", telefone="(19) 99333-4455"),
        Professor(nome="Fernanda Costa Rocha", rua="Rua das Palmeiras", numero="15",
                   bairro="Bonfim", cidade="Hortolândia", estado="SP", telefone="(19) 99444-5566"),
        Professor(nome="André Luiz Martins", rua="Rua Bahia", numero="300",
                   bairro="Centro", cidade="Sumaré", estado="SP", telefone="(19) 99555-6677"),
    ]
    db.add_all(professores)
    db.commit()

    # ---------------- Alunos ----------------
    alunos = [
        Aluno(nome="Ana Beatriz Santos", rua="Rua Amazonas", numero="10", bairro="Centro",
              cidade="Hortolândia", estado="SP", telefone="(19) 98111-0001"),
        Aluno(nome="Bruno Henrique Silva", rua="Rua Paraná", numero="22", bairro="Jardim Amanda",
              cidade="Hortolândia", estado="SP", telefone="(19) 98111-0002"),
        Aluno(nome="Camila Fernandes Dias", rua="Rua Goiás", numero="33", bairro="Vila Real",
              cidade="Hortolândia", estado="SP", telefone="(19) 98111-0003"),
        Aluno(nome="Diego Almeida Rocha", rua="Rua Minas Gerais", numero="44", bairro="Jardim Nova Europa",
              cidade="Campinas", estado="SP", telefone="(19) 98111-0004"),
        Aluno(nome="Eduarda Ramos Costa", rua="Rua Ceará", numero="55", bairro="Centro",
              cidade="Sumaré", estado="SP", telefone="(19) 98111-0005"),
        Aluno(nome="Felipe Nogueira Souza", rua="Rua Bahia", numero="66", bairro="Jardim São Paulo",
              cidade="Sumaré", estado="SP", telefone="(19) 98111-0006"),
        Aluno(nome="Gabriela Martins Lopes", rua="Rua Piauí", numero="77", bairro="Vila Brasil",
              cidade="Monte Mor", estado="SP", telefone="(19) 98111-0007"),
        Aluno(nome="Henrique Barbosa Melo", rua="Rua Sergipe", numero="88", bairro="Centro",
              cidade="Monte Mor", estado="SP", telefone="(19) 98111-0008"),
        Aluno(nome="Isabela Cardoso Teixeira", rua="Rua Alagoas", numero="99", bairro="Jardim Planalto",
              cidade="Hortolândia", estado="SP", telefone="(19) 98111-0009"),
        Aluno(nome="João Pedro Azevedo", rua="Rua Pernambuco", numero="101", bairro="Vila Esperança",
              cidade="Campinas", estado="SP", telefone="(19) 98111-0010"),
    ]
    db.add_all(alunos)
    db.commit()

    # ---------------- Disciplinas ----------------
    disciplinas = [
        Disciplina(nome="Matemática", horario="Seg/Qua 08:00-10:00", professor_id=professores[0].id),
        Disciplina(nome="Português", horario="Ter/Qui 08:00-10:00", professor_id=professores[1].id),
        Disciplina(nome="História", horario="Seg/Qua 10:00-12:00", professor_id=professores[2].id),
        Disciplina(nome="Geografia", horario="Ter/Qui 10:00-12:00", professor_id=professores[3].id),
        Disciplina(nome="Ciências", horario="Sex 08:00-12:00", professor_id=professores[4].id),
        Disciplina(nome="Inglês", horario="Seg/Qua 14:00-16:00", professor_id=professores[1].id),
    ]
    db.add_all(disciplinas)
    db.commit()

    # ---------------- Matrículas + notas ----------------
    matriculas = [
        Matricula(aluno_id=alunos[0].id, disciplina_id=disciplinas[0].id, nota1=7.5, nota2=8.0, nota3=6.5, nota4=9.0),
        Matricula(aluno_id=alunos[1].id, disciplina_id=disciplinas[0].id, nota1=5.0, nota2=4.5, nota3=6.0, nota4=5.5),
        Matricula(aluno_id=alunos[2].id, disciplina_id=disciplinas[0].id, nota1=9.0, nota2=8.5, nota3=9.5, nota4=10.0),
        Matricula(aluno_id=alunos[3].id, disciplina_id=disciplinas[0].id, nota1=6.0, nota2=7.0, nota3=5.5, nota4=6.5),
        Matricula(aluno_id=alunos[4].id, disciplina_id=disciplinas[0].id, nota1=8.0, nota2=7.5, nota3=8.5, nota4=9.0),

        Matricula(aluno_id=alunos[0].id, disciplina_id=disciplinas[1].id, nota1=8.5, nota2=9.0, nota3=8.0, nota4=8.5),
        Matricula(aluno_id=alunos[1].id, disciplina_id=disciplinas[1].id, nota1=6.5, nota2=7.0, nota3=6.0, nota4=6.5),
        Matricula(aluno_id=alunos[5].id, disciplina_id=disciplinas[1].id, nota1=7.0, nota2=6.5, nota3=7.5, nota4=8.0),
        Matricula(aluno_id=alunos[6].id, disciplina_id=disciplinas[1].id, nota1=5.5, nota2=5.0, nota3=6.0, nota4=5.5),
        Matricula(aluno_id=alunos[7].id, disciplina_id=disciplinas[1].id, nota1=9.5, nota2=9.0, nota3=9.5, nota4=10.0),

        Matricula(aluno_id=alunos[2].id, disciplina_id=disciplinas[2].id, nota1=7.0, nota2=7.5, nota3=8.0, nota4=7.5),
        Matricula(aluno_id=alunos[3].id, disciplina_id=disciplinas[2].id, nota1=6.0, nota2=6.5, nota3=5.5, nota4=6.0),
        Matricula(aluno_id=alunos[8].id, disciplina_id=disciplinas[2].id, nota1=8.5, nota2=8.0, nota3=9.0, nota4=8.5),
        Matricula(aluno_id=alunos[9].id, disciplina_id=disciplinas[2].id, nota1=4.5, nota2=5.0, nota3=5.5, nota4=4.0),

        Matricula(aluno_id=alunos[4].id, disciplina_id=disciplinas[3].id, nota1=7.0, nota2=7.0, nota3=7.0, nota4=7.0),
        Matricula(aluno_id=alunos[5].id, disciplina_id=disciplinas[3].id, nota1=8.0, nota2=8.5, nota3=7.5, nota4=8.0),
        Matricula(aluno_id=alunos[8].id, disciplina_id=disciplinas[3].id, nota1=6.5, nota2=6.0, nota3=7.0, nota4=6.5),
        Matricula(aluno_id=alunos[9].id, disciplina_id=disciplinas[3].id, nota1=9.0, nota2=8.5, nota3=9.0, nota4=9.5),

        Matricula(aluno_id=alunos[0].id, disciplina_id=disciplinas[4].id, nota1=6.0, nota2=6.5, nota3=5.0, nota4=6.0),
        Matricula(aluno_id=alunos[1].id, disciplina_id=disciplinas[4].id, nota1=7.5, nota2=8.0, nota3=7.0, nota4=7.5),
        Matricula(aluno_id=alunos[6].id, disciplina_id=disciplinas[4].id, nota1=9.0, nota2=9.5, nota3=8.5, nota4=9.0),
        Matricula(aluno_id=alunos[7].id, disciplina_id=disciplinas[4].id, nota1=5.0, nota2=4.0, nota3=5.5, nota4=5.0),

        Matricula(aluno_id=alunos[2].id, disciplina_id=disciplinas[5].id, nota1=8.0, nota2=7.5, nota3=8.5, nota4=8.0),
        Matricula(aluno_id=alunos[3].id, disciplina_id=disciplinas[5].id, nota1=6.5, nota2=7.0, nota3=6.0, nota4=6.5),
        Matricula(aluno_id=alunos[4].id, disciplina_id=disciplinas[5].id, nota1=9.5, nota2=9.0, nota3=9.5, nota4=9.0),
        Matricula(aluno_id=alunos[9].id, disciplina_id=disciplinas[5].id, nota1=7.0, nota2=6.5, nota3=7.5, nota4=7.0),
    ]
    db.add_all(matriculas)
    db.commit()

    # ---------------- Usuários (senha em MD5) ----------------
    usuarios = [
        Usuario(username="admin", senha_md5=md5("admin123"), nome="Administrador do Sistema", ativo=True),
        Usuario(username="secretaria", senha_md5=md5("secretaria2026"), nome="Secretaria Acadêmica", ativo=True),
    ]
    db.add_all(usuarios)
    db.commit()

    db.close()
    print("Banco populado com sucesso!")
    print("Login de teste -> usuário: admin | senha: admin123")


if __name__ == "__main__":
    run()
