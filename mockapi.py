import requests

BASE_URL = "https://68db5b9023ebc87faa32b3dc.mockapi.io/api/v1/users";

def test_create_user():
    response = requests.post(f"{BASE_URL}", json={'name': 'Vickz'})
    assert response.status_code == 201
    response_data = response.json()
    assert 'id' in response_data
    assert response_data['id'] == '55'
    assert response_data['name'] == 'Vickz'

def test_get_user():
    # Get the created user
    response = requests.get(f"{BASE_URL}")
    assert response.status_code == 200
   
    # Now process the response
    response_data = response.json()
   
    assert response_data[0]['name'] == 'Ruby Kuhn'
    assert response_data[0]['id'] == '1'

def test_delete_user():
    user_id = 10
    # Delete the created user
    response = requests.delete(f"{BASE_URL}/{user_id}")
    assert response.status_code == 200

    # Try to get the deleted user
    # response = requests.get(f"{BASE_URL}/users/{user_id}")
    # assert response.status_code == 404
    # assert response.json()['error'] == 'User not found'