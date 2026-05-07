import pytest
import sys
import pickle
from unittest.mock import MagicMock

# Mock pickle.load so we don't need to load the real model/encoder
original_pickle_load = pickle.load
def mock_pickle_load(file, *args, **kwargs):
    if hasattr(file, 'name') and ('model' in file.name or 'encoder' in file.name):
        return MagicMock()
    return original_pickle_load(file, *args, **kwargs)

pickle.load = mock_pickle_load

from app import app, db, Users

@pytest.fixture
def client():
    # Configure the app for testing
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:' # Use in-memory database for tests
    app.config['WTF_CSRF_ENABLED'] = False
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client

def test_index_page(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Pet_AnimalHospitalCare_System' in response.data or b'HOS' in response.data

def test_login_page(client):
    response = client.get('/login')
    assert response.status_code == 200

def test_register_page(client):
    response = client.get('/register')
    assert response.status_code == 200

def test_contact_page(client):
    response = client.get('/contact')
    assert response.status_code == 200

def test_medicine_page(client):
    response = client.get('/medicine')
    assert response.status_code == 200

def test_hospitals_page(client):
    response = client.get('/hospitals')
    assert response.status_code == 200

def test_video_call_page(client):
    response = client.get('/video_call')
    assert response.status_code == 200

def test_report_page(client):
    response = client.get('/report')
    assert response.status_code == 200

def test_hosbot_page(client):
    response = client.get('/HosBot')
    assert response.status_code == 200
