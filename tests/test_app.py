from fastapi.testclient import TestClient

from src.app import app, activities


client = TestClient(app)


def test_signup_and_unregister_participant():
    activity_name = "Chess Club"
    email = "newstudent@mergington.edu"

    activity = activities[activity_name]
    if email in activity["participants"]:
        activity["participants"].remove(email)

    signup_response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email},
    )
    assert signup_response.status_code == 200
    assert email in activity["participants"]

    unregister_response = client.delete(
        f"/activities/{activity_name}/participants/{email}"
    )
    assert unregister_response.status_code == 200
    assert email not in activity["participants"]
