import pytest
import sys
import pickle
from unittest.mock import MagicMock

# Mock pickle.load so we don't need to load the real model/encoder
original_pickle_load = pickle.load
def mock_pickle_load(file, *args, **kwargs):
    if hasattr(file, 'name'):
        if 'model' in file.name:
            mock_model = MagicMock()
            mock_model.predict.return_value = [0]
            return mock_model
        if 'encoder' in file.name:
            mock_encoder = MagicMock()
            mock_encoder.inverse_transform.return_value = ['Healthy']
            return mock_encoder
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
        with app.app_context():
            db.session.remove()
            db.drop_all()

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

def test_predict_endpoint(client):
    data = {
        'age': '2',
        'temperature': '39',
        'symptom1': 'fever',
        'symptom2': 'cough',
        'symptom3': '',
        'description': 'dog is sick'
    }
    response = client.post('/predict', json=data)
    assert response.status_code == 200
    assert response.json['predicted_disease'] == 'Healthy'
    
    # Check if report was saved
    from app import Report
    report = Report.query.first()
    assert report is not None
    assert report.predicted_disease == 'Healthy'
    assert report.symptoms == 'fever cough'

def test_login_api_invalid(client):
    response = client.post('/login', json={'email': 'wrong@test.com', 'password': '123'})
    assert response.status_code == 401
    assert response.json['success'] == False

def test_register_api_existing_user(client):
    # Add a user directly
    from app import db, Users
    from werkzeug.security import generate_password_hash
    user = Users(username='test', email='test@test.com', password_hash=generate_password_hash('123'))
    db.session.add(user)
    db.session.commit()

    response = client.post('/register', json={
        'full_name': 'Test User',
        'email': 'test@test.com',
        'password': '123',
        'phone_number': '+1234567890'
    })
    assert response.status_code == 400
    assert response.json['message'] == 'Email already registered'
