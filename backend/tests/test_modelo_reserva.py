from fastapi.testclient import TestClient

from app.config import settings
from app.main import app
from app.services import ia

client = TestClient(app)

USUARIO = {"nome": "Professora Ana", "email": "ana@escola.com", "senha": "segredo123"}
PEDIDO = {
    "disciplina": "Matemática",
    "serie": "6º ano",
    "tema": "soma de frações",
    "quantidade": 1,
    "niveis": ["reforco"],
}


class _Resposta:
    """Resposta falsa do Gemini: sempre devolve o erro 503 (serviço sobrecarregado)."""

    def __init__(self, status):
        self.status_code = status
        self.text = ""

    def json(self):
        return {}


def _entrar() -> dict:
    client.post("/auth/cadastro", json=USUARIO)
    token = client.post("/auth/login", json={"email": USUARIO["email"], "senha": USUARIO["senha"]}).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def _simular_gemini_fora_do_ar(monkeypatch, modelo_reserva: str) -> list:
    """Faz todas as chamadas ao Gemini responderem 503 e guarda o endereço de cada uma."""
    enderecos = []

    def falso_post(url, *args, **kwargs):
        enderecos.append(url)
        return _Resposta(503)

    monkeypatch.setattr(settings, "ai_provider", "gemini")
    monkeypatch.setattr(settings, "gemini_api_key", "chave-de-teste")
    monkeypatch.setattr(settings, "gemini_model", "modelo-principal")
    monkeypatch.setattr(settings, "gemini_fallback_model", modelo_reserva)
    monkeypatch.setattr(ia.time, "sleep", lambda segundos: None)  # sem esperar de verdade
    monkeypatch.setattr(ia.httpx, "post", falso_post)
    return enderecos


def test_sem_modelo_reserva_configurado_so_tenta_o_principal(monkeypatch):
    enderecos = _simular_gemini_fora_do_ar(monkeypatch, "")
    resposta = client.post("/atividades/gerar", json=PEDIDO, headers=_entrar())
    assert resposta.status_code == 502
    assert "temporário 503" in resposta.json()["detail"]
    assert len(enderecos) == ia.TENTATIVAS


def test_reserva_igual_ao_principal_nao_repete_as_tentativas(monkeypatch):
    enderecos = _simular_gemini_fora_do_ar(monkeypatch, "modelo-principal")
    resposta = client.post("/atividades/gerar", json=PEDIDO, headers=_entrar())
    assert resposta.status_code == 502
    assert len(enderecos) == ia.TENTATIVAS


def test_mensagem_quando_os_dois_modelos_estao_fora_do_ar(monkeypatch):
    enderecos = _simular_gemini_fora_do_ar(monkeypatch, "modelo-reserva")
    resposta = client.post("/atividades/gerar", json=PEDIDO, headers=_entrar())
    assert resposta.status_code == 502
    assert "reserva" in resposta.json()["detail"]
    assert len(enderecos) == 2 * ia.TENTATIVAS
    assert "modelo-principal" in enderecos[0]
    assert "modelo-reserva" in enderecos[-1]
