import sys

sys.path.insert(0, '/app')

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def run_tests():
    print(" Запуск тестов API...")

    resp = client.post("/chats/", json={"title": "Тестовый чат"})
    assert resp.status_code == 200, f"Ошибка создания чата: {resp.status_code}"
    chat_id = resp.json()["id"]
    print(f"Чат создан: ID={chat_id}")

    resp = client.post(
        f"/chats/{chat_id}/messages/",
        json={"text": "Тестовое сообщение"}
    )
    assert resp.status_code == 200
    print(f"Сообщение создано в чате {chat_id}")

    resp = client.get(f"/chats/{chat_id}")
    assert resp.status_code == 200
    assert "messages" in resp.json()
    print(f" Чат получен, сообщений: {len(resp.json()['messages'])}")

    resp = client.get("/chats/999999")
    assert resp.status_code == 404
    print(" 404 ошибка работает")

    resp = client.delete(f"/chats/{chat_id}")
    assert resp.status_code == 204
    print(" Чат удалён")

    print("\n ВСЕ ТЕСТЫ ПРОЙДЕНЫ!")


if __name__ == "__main__":
    run_tests()