from django.test import Client


def test_home_page_returns_html():
    client = Client()
    response = client.get('/')

    assert response.status_code == 200
    assert 'Aurora Django API hazır' in response.content.decode('utf-8')
    assert 'Admin Paneline Git' in response.content.decode('utf-8')
