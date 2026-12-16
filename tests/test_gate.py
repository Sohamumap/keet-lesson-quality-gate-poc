from gate import check_question, check_course
S = "Photosynthesis turns sunlight into chemical energy stored in glucose."

def test_good_question():
    assert check_question({"options": ["Glucose", "Salt", "Iron"], "answer": "Glucose"}, S) == []

def test_bad_key():
    assert "answer key is not one of the options" in check_question({"options": ["A", "B", "C"], "answer": "D"}, S)

def test_unsupported():
    assert "answer is not supported by the explainer script" in check_question({"options": ["Mitochondria", "Salt", "Iron"], "answer": "Mitochondria"}, S)

def test_duplicates():
    assert "duplicate options" in check_question({"options": ["Glucose", "glucose", "Iron"], "answer": "Glucose"}, S)

def test_concept_order():
    c = {"lessons": [{"title": "t", "level": 1, "requires": ["x"], "script": "", "quiz": []}]}
    r = check_course(c)
    assert not r["pass"] and "before any lesson" in r["lessons"][0]["issues"][0]
