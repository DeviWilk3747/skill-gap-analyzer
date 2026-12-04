"""Tests for posting CRUD, skill CRUD, per-user isolation, and the skill-gap report."""


def create_posting(client, title="Backend Engineer", company="Acme", raw_text="Python and Docker"):
    return client.post("/api/postings", json={"title": title, "company": company, "raw_text": raw_text})


def test_create_posting_requires_all_fields(auth_client):
    response = create_posting(auth_client, title="")
    assert response.status_code == 400


def test_create_posting_rejects_non_json(auth_client):
    response = auth_client.post("/api/postings", data="null", content_type="application/json")
    assert response.status_code == 400


def test_list_postings_includes_skills(auth_client):
    create_posting(auth_client)
    response = auth_client.get("/api/postings")
    assert response.status_code == 200
    postings = response.get_json()
    assert len(postings) == 1
    assert "Python" in postings[0]["skills"]


def test_single_posting_not_found(auth_client):
    assert auth_client.get("/api/postings/9999").status_code == 404


def test_user_cannot_read_another_users_posting(auth_client, other_client):
    posting_id = create_posting(other_client).get_json()["id"]
    assert auth_client.get(f"/api/postings/{posting_id}").status_code == 404


def test_delete_posting_removes_it(auth_client):
    posting_id = create_posting(auth_client).get_json()["id"]
    assert auth_client.delete(f"/api/postings/{posting_id}").status_code == 204
    assert auth_client.get(f"/api/postings/{posting_id}").status_code == 404


def test_delete_missing_posting_returns_404(auth_client):
    assert auth_client.delete("/api/postings/9999").status_code == 404


def test_gaps_counts_missing_skills_across_postings(auth_client):
    auth_client.post("/api/skills", json={"skill_name": "Python", "proficiency": "Advanced"})
    create_posting(auth_client, raw_text="Python and Docker")
    create_posting(auth_client, raw_text="Docker and AWS")

    response = auth_client.get("/api/gaps")
    assert response.status_code == 200
    gaps = {g["skill"]: g["count"] for g in response.get_json()}

    assert "Python" not in gaps          # the user already has it
    assert gaps["Docker"] == 2           # missing in both postings
    assert response.get_json()[0]["skill"] == "Docker"  # most common first


def test_skill_requires_fields(auth_client):
    response = auth_client.post("/api/skills", json={"skill_name": "", "proficiency": ""})
    assert response.status_code == 400


def test_skill_rejects_non_json(auth_client):
    response = auth_client.post("/api/skills", data="null", content_type="application/json")
    assert response.status_code == 400


def test_get_and_delete_skill(auth_client):
    skill_id = auth_client.post(
        "/api/skills", json={"skill_name": "Go", "proficiency": "Beginner"}
    ).get_json()["id"]

    assert auth_client.get(f"/api/skills/{skill_id}").status_code == 200
    assert auth_client.delete(f"/api/skills/{skill_id}").status_code == 204
    assert auth_client.get(f"/api/skills/{skill_id}").status_code == 404


def test_delete_missing_skill_returns_404(auth_client):
    assert auth_client.delete("/api/skills/9999").status_code == 404
