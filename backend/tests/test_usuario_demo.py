from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app.config import settings
from app.main import app
from app.models import Usuario
from app.services import usuarios

client = TestClient(app)


def test_usuario_demo_e_criado_uma_unica_vez(banco, monkeypatch):
    monkeypatch.setattr(settings, "demo_email", "Demo@Escola.com")
    monkeypatch.setattr(settings, "demo_senha", "demo1234")

    with Session(banco) as sessao:
        usuarios.semear_demo(sessao)
        usuarios.semear_demo(sessao)  # a segunda vez não pode duplicar
        todos = sessao.exec(select(Usuario)).all()

    assert len(todos) == 1
    assert todos[0].email == "demo@escola.com"  # o e-mail é guardado em minúsculas

    login = client.post("/auth/login", json={"email": "demo@escola.com", "senha": "demo1234"})
    assert login.status_code == 200


def test_sem_configuracao_nao_cria_usuario_demo(banco, monkeypatch):
    monkeypatch.setattr(settings, "demo_email", "")
    monkeypatch.setattr(settings, "demo_senha", "")

    with Session(banco) as sessao:
        usuarios.semear_demo(sessao)
        assert sessao.exec(select(Usuario)).all() == []
